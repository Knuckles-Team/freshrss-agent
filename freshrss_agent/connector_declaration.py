"""What FreshRSS provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Read your FreshRSS feeds, mark items read or starred, and subscribe, label or unsubscribe from feeds.",
    asks=(
        "How many unread items do I have in each feed?",
        "Show me the latest unread articles in my Technology category.",
        "Subscribe me to https://example.com/feed.xml and put it in the News category.",
    ),
    example=ProfileExample(
        tool="freshrss_unread_count",
        arguments={},
        text="Returns the unread count for each stream; nothing changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Reading",
            can_do="List categories, fetch the items of a stream or specific items, and see unread counts.",
            tools=(
                "freshrss_categories",
                "freshrss_stream_contents",
                "freshrss_item_contents",
                "freshrss_unread_count",
            ),
        ),
        ProfilePurpose(
            purpose="Item state",
            can_do="Mark items as read and star or unstar them.",
            tools=("freshrss_mark_read", "freshrss_star"),
        ),
        ProfilePurpose(
            purpose="Subscriptions",
            can_do="List your feed subscriptions, subscribe, unsubscribe and add a category label to a feed.",
            tools=(
                "freshrss_subscription_list",
                "freshrss_subscribe",
                "freshrss_unsubscribe",
                "freshrss_label",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load feed items and subscriptions into the knowledge graph.",
            tools=("freshrss_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="FRESHRSS_URL",
            required=True,
            meaning="Address of your FreshRSS server.",
            example="https://freshrss.example.com",
        ),
        ProfileSetting(
            name="FRESHRSS_USER",
            required=True,
            meaning="Your FreshRSS user name.",
            example="alice",
        ),
        ProfileSetting(
            name="FRESHRSS_API_PASSWORD",
            required=True,
            meaning="The API password set in your FreshRSS profile.",
            example="your-api-password",
        ),
        ProfileSetting(
            name="FRESHRSS_KG_AUTO_INGEST",
            required=False,
            meaning="Set to false to stop reads from loading items into the knowledge graph automatically.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    profile=PROFILE,
    title="FreshRSS",
    capabilities=(
        CapabilityClaim(id="feeds", tool="freshrss_subscription_list"),
    ),
    dashboard=DashboardCard(widget_type="freshrss", name="FreshRSS", category="Productivity", icon="rss", env_prefix="FRESHRSS"),
)
