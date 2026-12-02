#!/usr/bin/python
"""GReader (Google Reader compatible) HTTP base client for FreshRSS."""

import logging
from typing import Any

import httpx
from scion_sdk.exceptions import AuthError, UnauthorizedError
from scion_sdk.http.client import build_http_client
from scion_sdk.http.options import HttpClientOptions
from scion_sdk.tls.profile import ResolvedTLSProfile
from scion_sdk.tls.resolve import resolve_tls_profile
from scion_sdk.utilities import get_logger

logger = get_logger(__name__)


def _form_fields(data: Any | None) -> Any | None:
    """Normalise form ``data`` for httpx, which rejects a list of key/value tuples.

    GReader writes repeat keys (``i`` once per item id), so repeated keys become a
    list value, which httpx encodes as repeated form fields.
    """
    if not isinstance(data, (list, tuple)):
        return data
    fields: dict[str, Any] = {}
    for key, value in data:
        if key in fields:
            existing = fields[key]
            fields[key] = (
                [*existing, value] if isinstance(existing, list) else [existing, value]
            )
        else:
            fields[key] = value
    return fields


class FreshRSSClientBase:
    """Base client for the FreshRSS Google Reader compatible API (GReader).

    Implements the GReader auth flow:
      1. ``ClientLogin`` exchanges ``Email``/``Passwd`` for an ``Auth`` token.
      2. Authenticated requests send ``Authorization: GoogleLogin auth=<token>``.
      3. Write actions require a short-lived POST token (``T`` form field) fetched
         from the ``token`` endpoint.
      4. On HTTP 401 the client re-runs ClientLogin once and retries.
    """

    def __init__(
        self,
        base_url: str | None,
        username: str | None,
        api_password: str | None,
        tls_profile: ResolvedTLSProfile | None = None,
    ):
        self.base_url = (base_url or "").rstrip("/")
        self.username = username or ""
        self.api_password = api_password or ""
        self.tls_profile = tls_profile or resolve_tls_profile("freshrss")
        self.session = build_http_client(
            HttpClientOptions(
                base_url=self.base_url,
                tls=self.tls_profile,
                allow_plaintext=self.base_url.startswith("http://"),
            )
        )
        self._auth_token: str | None = None

    # -- internals -----------------------------------------------------------

    def _greader_url(self, path: str) -> str:
        return f"{self.base_url}/api/greader.php/{path.lstrip('/')}"

    def _login(self) -> str:
        """Run ClientLogin and cache the ``Auth`` token."""
        url = self._greader_url("accounts/ClientLogin")
        response = self.session.post(
            url,
            data={"Email": self.username, "Passwd": self.api_password},
            timeout=30,
        )
        if response.status_code in (401, 403):
            logger.error("FreshRSS ClientLogin failed: %s", response.status_code)
            raise AuthError if response.status_code == 401 else UnauthorizedError
        response.raise_for_status()
        token: str | None = None
        for line in response.text.splitlines():
            if line.startswith("Auth="):
                token = line[len("Auth=") :].strip()
                break
        if not token:
            raise AuthError
        self._auth_token = token
        return token

    def _auth_headers(self) -> dict[str, str]:
        if not self._auth_token:
            self._login()
        return {"Authorization": f"GoogleLogin auth={self._auth_token}"}

    def get_auth_headers_for_logging(self) -> dict[str, str]:
        """Return auth headers with credentials redacted — for logging only."""
        return {"Authorization": "GoogleLogin auth=[REDACTED]"}

    def _get_write_token(self) -> str:
        """Fetch a short-lived POST token required by write actions."""
        response = self.session.get(
            self._greader_url("reader/api/0/token"),
            headers=self._auth_headers(),
            timeout=30,
        )
        if response.status_code == 401:
            self._login()
            response = self.session.get(
                self._greader_url("reader/api/0/token"),
                headers=self._auth_headers(),
                timeout=30,
            )
        response.raise_for_status()
        return response.text.strip()

    def request(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        data: Any | None = None,
    ) -> Any:
        """Issue an authenticated GReader request, retrying once on 401.

        ``output=json`` is always injected so JSON responses are returned. The
        JSON body is decoded when possible; otherwise the raw text is returned.
        """
        params = dict(params or {})
        params.setdefault("output", "json")
        url = self._greader_url(path)
        data = _form_fields(data)

        def _send() -> httpx.Response:
            return self.session.request(
                method,
                url,
                params=params,
                data=data,
                headers=self._auth_headers(),
                timeout=60,
            )

        response = _send()
        if response.status_code == 401:
            # Token expired — re-login once and retry.
            self._auth_token = None
            response = _send()
        if response.status_code == 401:
            logger.error("FreshRSS request unauthorized after re-login: %s", url)
            raise AuthError
        response.raise_for_status()
        try:
            return response.json()
        except ValueError:
            return {"status": response.status_code, "text": response.text}

    def set_debug(self, debug: bool = False) -> None:
        logger.setLevel(logging.DEBUG if debug else logging.ERROR)

    def close(self) -> None:
        """Release transport resources and runtime-only TLS material."""
        self.session.close()
        self.tls_profile.cleanup()
