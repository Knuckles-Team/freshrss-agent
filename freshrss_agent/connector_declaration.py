"""What FreshRSS provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="FreshRSS",
    capabilities=(
        CapabilityClaim(id="feeds", tool="freshrss_subscription_list"),
    ),
    dashboard=DashboardCard(widget_type="freshrss", name="FreshRSS", category="Productivity", icon="rss", env_prefix="FRESHRSS"),
)
