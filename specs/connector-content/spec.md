# CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.knowledge.freshrss-agent — freshrss-agent

Owner: freshrss-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `freshrss-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `freshrss-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - The pack extends only the core ontology (Priority: P1)

The fleet operator and the engine rely on this behaviour of ``: its pack adds terms under the core ontology and declares no second copy of a core term. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `` connector built from the default branch, **When** `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` runs, **Then** the served Turtle declares none of the listed core terms.

### Edge Cases

- If `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: The pack extends only the core ontology. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R002`.
- **FR-003**: Feed curator agent: keep the subscription list and its categories tidy and free of duplicates. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R004`.
- **FR-004**: Feed reader agent. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R005`.
- **FR-005**: Knowledge curator agent. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R006`.
- **FR-006**: FreshRSS operator agent. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R007`.
- **FR-007**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-002**: The served Turtle declares none of the listed core terms. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `freshrss-feed-curator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R004`.
- **SC-004**: The prompt `freshrss-feed-reader` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R005`.
- **SC-005**: The prompt `freshrss-knowledge-curator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R006`.
- **SC-006**: The prompt `freshrss-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R007`.
- **SC-007**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R008`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R002` | plan.md Production caller chain | T-002 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-003 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R004` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-FRESHRSS-AGENT-CONNECTOR-CONTENT-R008` | plan.md Production caller chain | T-007 | tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names |
