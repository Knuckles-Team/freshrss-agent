#!/usr/bin/python

"""Authentication.

Priority:
1. **OIDC Delegation** (RFC 8693 Token Exchange) — when ``ENABLE_DELEGATION`` is
   active, exchanges the IdP-issued user token for a downstream access token via
   ``scion_sdk.auth.delegation``.
2. **Fixed credentials** — falls back to the ``FRESHRSS_API_PASSWORD`` env var.

For a multi-tenant service, add an ``instances.py`` that resolves a configured
instance NAME (from ``<service>_instances`` in ``~/.config/scion-sdk/config.json``)
to ``(url, token, tls_profile)`` and call it here before the delegation/fixed paths — see
``gitlab_api.instances`` (CONCEPT:AU-KG.backend.declared-columns-so-schema) for the golden pattern.
"""

import logging

from scion_sdk.config import setting
from scion_sdk.exceptions import AuthError, UnauthorizedError
from scion_sdk.http.client import build_http_client
from scion_sdk.http.options import HttpClientOptions
from scion_sdk.tls.profile import ResolvedTLSProfile
from scion_sdk.tls.resolve import resolve_tls_profile

from .api import ApiClientSystem

logger = logging.getLogger(__name__)
_client = None

# Sensitive field names to mask in log output
_SENSITIVE_KEYS = frozenset(
    {
        "api_password",
        "token",
        "access_token",
        "password",
        "passwd",
        "secret",
        "credential",
        "api_key",
        "apikey",
        "authorization",
    }
)


def _mask(value: str, visible: int = 4) -> str:
    """Return *value* with the middle masked for safe logging."""
    if not value:
        return "[EMPTY]"
    if len(value) <= visible:
        return value[:2] + "****"
    return value[:visible] + "****" + value[-2:]


def _sanitize_kwargs(kwargs: dict[str, str]) -> dict[str, str]:
    """Redact sensitive fields from logging kwargs."""
    return {
        k: (_mask(v) if k.lower() in _SENSITIVE_KEYS else v)
        for k, v in kwargs.items()
    }


def _log_auth(message: str, **kwargs: str) -> None:
    """Log a message with sensitive fields automatically redacted."""
    extra = kwargs.get("extra", {})
    clean_extra = _sanitize_kwargs(extra)
    if clean_extra:
        logger.info(message, extra={"_auth_context": clean_extra})
    else:
        logger.info(message)


def get_client(
    url: str | None = None,
    token: str | None = None,
    tls_profile: ResolvedTLSProfile | None = None,
    config: dict | None = None,
) -> ApiClientSystem:
    """Get or create a singleton API client (OIDC delegation or fixed credentials)."""
    global _client
    if _client is not None:
        return _client

    base_url = url or setting("FRESHRSS_URL", "http://localhost:8080")
    api_password = token or setting("FRESHRSS_API_PASSWORD", "")
    username = setting("FRESHRSS_USER", "")
    if tls_profile is None:
        tls_profile = resolve_tls_profile(
            "freshrss",
            profile_name=setting("FRESHRSS_TLS_PROFILE", "") or None,
            profile_ref=setting("FRESHRSS_TLS_PROFILE_REF", "") or None,
        )

    from scion_sdk.auth.delegation import (
        DelegationSettings,
        current_user_token,
        exchange_token,
    )

    delegation_settings = DelegationSettings.from_settings()
    enabled = (
        bool(config.get("enable_delegation", False))
        if config is not None
        else delegation_settings.enabled
    )

    # --- Path 1: OIDC Delegation (RFC 8693 Token Exchange) ---
    if enabled:
        try:
            subject_token = current_user_token()
            if not subject_token:
                raise AuthError("no verified caller token to delegate")
            with build_http_client(
                HttpClientOptions(
                    base_url=delegation_settings.token_endpoint, tls=tls_profile
                )
            ) as http_client:
                access_token = exchange_token(
                    delegation_settings,
                    subject_token=subject_token,
                    http_client=http_client,
                )
            logger.info("Using OIDC delegated token")
            _client = ApiClientSystem(
                base_url=base_url,
                username=username,
                api_password=access_token.value,
                tls_profile=tls_profile,
            )
            return _client
        except Exception as e:
            logger.error(
                "OIDC delegation failed",
                extra={"error_type": type(e).__name__},
            )
            raise RuntimeError("Token exchange failed") from e

    # --- Path 2: Fixed Credentials (FRESHRSS_API_PASSWORD) ---
    logger.info("Using fixed credentials")
    try:
        _client = ApiClientSystem(
            base_url=base_url,
            username=username,
            api_password=api_password,
            tls_profile=tls_profile,
        )
    except (AuthError, UnauthorizedError) as e:
        raise RuntimeError(
            "AUTHENTICATION ERROR: The credentials provided are not valid. "
            "Check the runtime API password and URL configuration."
        ) from e
    except Exception as e:
        raise RuntimeError(
            f"AUTHENTICATION ERROR: Failed to instantiate client. "
            f"Error details: {str(e)}"
        ) from e

    return _client
