# FreshRSS

[Pages](https://knuckles-team.github.io/freshrss-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=freshrss-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/freshrss-agent)](https://pypi.org/project/freshrss-agent/) [![License](https://img.shields.io/pypi/l/freshrss-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/freshrss-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/freshrss-agent/actions/workflows/connector.yml)

Read your FreshRSS feeds, mark items read or starred, and subscribe, label or unsubscribe from feeds.

## What you can ask

- How many unread items do I have in each feed?
- Show me the latest unread articles in my Technology category.
- Subscribe me to https://example.com/feed.xml and put it in the News category.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="FreshRSS tools")`. Arbora serves this connector as the fleet server `freshrss-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `freshrss-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install freshrss-agent
FRESHRSS_URL=https://freshrss.example.com FRESHRSS_USER=alice FRESHRSS_API_PASSWORD=your-api-password freshrss-agent --transport stdio
```

## Example

Returns the unread count for each stream; nothing changes.

```python
act(
    op="fleet.call",
    params={
        "server": "freshrss-agent",
        "tool": "freshrss_unread_count",
        "arguments": {},
    },
)
```

## Tools by purpose

12 tools; 4 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Reading | List categories, fetch the items of a stream or specific items, and see unread counts. | `freshrss_item_contents` |
| Item state | Mark items as read and star or unstar them. | `freshrss_mark_read`, `freshrss_star` |
| Subscriptions | List your feed subscriptions, subscribe, unsubscribe and add a category label to a feed. | `freshrss_label`, `freshrss_subscribe`, `freshrss_unsubscribe` |
| Knowledge graph | Load feed items and subscriptions into the knowledge graph. | `freshrss_ingest_items`, `freshrss_ingest_subscriptions` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `FRESHRSS_URL` | yes | Address of your FreshRSS server. |
| `FRESHRSS_USER` | yes | Your FreshRSS user name. |
| `FRESHRSS_API_PASSWORD` | yes | The API password set in your FreshRSS profile. |
| `FRESHRSS_KG_AUTO_INGEST` | no | Set to false to stop reads from loading items into the knowledge graph automatically. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
