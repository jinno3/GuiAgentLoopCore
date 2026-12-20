# GuiAgentLoopCore — Durable Long-Term Plan

This is the durable overall plan derived from [PURPOSE.md](../PURPOSE.md) and
the repository's actual acceptance evidence. It survives the completion of any
temporary goal and is never retired when short-term work finishes. The
short-term plan, priorities, and Plan IDs live in [ORDER.md](../ORDER.md);
Work state and evidence live in [MILESTONES.md](MILESTONES.md); the single
active outcome and pointer live in [GOAL.md](GOAL.md); the worker procedure
lives in [DOT.md](DOT.md).

- Business reference: none. No `business_id` or business-goal revision has
  been supplied; this plan starts from the repository purpose.
- Governing sources: [PURPOSE.md](../PURPOSE.md),
  [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md), [AGENTS.md](../AGENTS.md),
  and [LOOP.md](../LOOP.md). Canonical concepts and invariants live in
  `.concept/ontology.yml` and `.concept/invariants.yml`.

## Durable outcomes

| Outcome | Source objective | Current disposition | Evidence |
|---|---|---|---|
| Centralized conversation management with monotonic `State` (INIT → RUNNING → STOP) | PURPOSE O1, O2 | Maintained by the existing `Interpreter` core and invariant tests. | `.concept/invariants.yml` (INV-STATE-001/002) and the existing core test suite under `tests/gui_agent_loop_core/`. |
| Role-based `Agent` coordination with fixed role vocabulary | PURPOSE O3 | Maintained by the existing `Agent` schema and connectors. | `.concept/ontology.yml` (Agent, Connector) and `gui_agent_loop_core/connector_impl/`. |
| `Backend` boundary: every declared Backend value has a documented, testable support disposition | PURPOSE O4 | Active. Plan `PLAN-GALC-BACKEND-001`; ready Work `WP-GALC-BACKEND-001` makes the declared but unimplemented `STREAMSYNC` value fail explicitly. | [MILESTONES.md](MILESTONES.md) evidence table; `gui_agent_loop_core/schema/backend/schema.py`; `tests/gui_agent_loop_core/backend/`. |
| Type-safe `Message` processing with enumerated types | PURPOSE O5 | Maintained by the existing message schema and validation. | `gui_agent_loop_core/schema/message/schema.py` and its tests. |

## Dependencies

- `WP-GALC-BACKEND-001` (explicit unsupported-Backend failure) has no external
  dependency.
- A second supported Backend (`WP-GALC-BACKEND-002`) waits for an owner
  decision selecting a framework and permitting any required dependency. No
  such decision exists; no dependency may be added without it.

## Revision criteria

Re-evaluate this durable plan when:

- [PURPOSE.md](../PURPOSE.md) changes its objectives or success conditions.
- The declared `Backend` values, the shared component contract, or their
  acceptance evidence change.
- A Work is accepted or rejected in [MILESTONES.md](MILESTONES.md).
- An owner decision supplies a business reference or authorizes a second
  GUI framework dependency.

When revising, preserve existing Plan IDs and unaffected Work IDs, and keep
the single GOAL pointer consistent with the then-current short-term plan in
[ORDER.md](../ORDER.md).
