# CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION — SDK centralization

## Outcome

The connector must use the shared SDK for HTTP transport, retries, and pagination.
It must keep every tool and its behavior unchanged.

## Scope and owner

The `freshrss-agent` repository owns FreshRSS operations and mappings.
The shared connector SDK owns the governed HTTP client, retry policy, and pagination checks.
Rows are governed by SCION-CENTRALIZED-CAPABILITIES-R014 in the SDK specification.

Component: Connector integration
Part: conn.knowledge.freshrss-agent — freshrss-agent
References: [Connector SDK](https://github.com/Knuckles-Team/scion-sdk/blob/main/specs/centralized-capabilities/plan.md)
Code: ../../freshrss_agent/api/api_client_base.py ../../tests/test_sdk_centralization.py

## Non-goals

This specification grants no service access, credential creation, or deployment exception.
The connector must not carry its own retry loops or direct HTTP library pins.

## Requirements

See [requirements.md](requirements.md), [plan.md](plan.md), and [test-spec.md](test-spec.md).

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - SDK centralization (Priority: P1)

The connector must use the shared SDK for HTTP transport, retries, and pagination.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION-R001` (governed http) is exercised, **Then** `tests/test_sdk_centralization.py::test_api_client_uses_sdk_http_client` must observe an SDK client and no `requests` import.

### Edge Cases

- If `CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION-R001` is not met, its proving test fails: governed http.

## Requirements

- **FR-001**: Governed HTTP. Rows: `CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION-R001`.

## Success Criteria

- **SC-001**: `tests/test_sdk_centralization.py::test_api_client_uses_sdk_http_client` must observe an SDK client and no `requests` import. Rows: `CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION-R001`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The onboarding video family follows the fleet's shared video pattern: every connector commits its own narration source and digest record, the explainer-video production skill renders it offline, and the hosting rule owned in pipelines publishes it as a release asset. The competency questions below answer the family's own surface; no cross-connector join enters the source.

### CQ-1 What does the connector video state?

- Join keys: none — the narration source joins no ontology classes; the scene content digest is the family's only identity.
- OWL: none — the family declares no properties and enters no vocabulary; the words are prose, not triples.
- SHACL: none — no shapes are declared; the bound test holds the JSON shape and the sentence ceilings instead.
- UQL: none — no graph queries exist; the surface is the README embed and the release asset.
- Source: `docs/video/script.json` — one sentence per beat; every sentence echoes a beat of this repository's README and the bound test proves the grounding.

### CQ-2 Where does the video publish and who hosts it?

- Join keys: none — publication joins no classes; the release asset URL is the stable identity.
- OWL: none — the hosting rule declares no ontology; it is a publication policy.
- SHACL: none — the release procedure gates the assets, not a graph; the bound test holds the embed vectors.
- UQL: none — no graph queries exist; consumers read the README link.
- Hosting rule: pipelines' video hosting rule (cited in prose above) — the video publishes as a release asset of the dedicated immutable `video-<version>` release; the Pages deploy carries zero video bytes.

### CQ-3 When does the video re-render?

- Join keys: none — the re-render rule keys on the scene content digest alone.
- OWL: none — the digest is a hash of the committed JSON, not an ontology record.
- SHACL: none — the digest check in the bound test is the only shape the record holds.
- UQL: none — no graph queries exist; the suite reads the record directly.
- Digest: the scene content digest recorded in `docs/video/digest.json` is the SHA-256 of the canonical JSON of the two scene sources, hashed in name order.

Cross-repo ID: PIPE-PAGES-R071 (pipelines' video hosting rule — the release-asset publication of CONN-FRESHRSS-AGENT-SDK-CENTRALIZATION-R005; it resolves against pipelines' main when its hosting PR merges).
