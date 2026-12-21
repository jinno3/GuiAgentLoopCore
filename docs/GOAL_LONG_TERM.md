# GuiAgentLoopCore — Durable Goal Plan

Durable overall plan derived from [PURPOSE.md](../PURPOSE.md). Short-term
outcomes, priorities, and active Plan IDs live in [ORDER.md](../ORDER.md);
Work state and acceptance evidence live in
[MILESTONES.md](MILESTONES.md). This plan is not retired when a temporary
goal finishes.

## Durable outcomes

| Outcome | Source purpose | Current evidence |
|---|---|---|
| Centralized conversation flow through `Interpreter` (O1) | [PURPOSE.md](../PURPOSE.md) | `gui_agent_loop_core/core/interpreter_manager.py`; exercised by `tests/gui_agent_loop_core/`. |
| Monotonic State lifecycle with hard invariants (O2) | [PURPOSE.md](../PURPOSE.md) | `.concept/invariants.yml` (INV-STATE-001/002); State schema in `gui_agent_loop_core/schema/core/schema.py`. |
| Role-based Agent coordination with clear boundaries (O3) | [PURPOSE.md](../PURPOSE.md) | Agent schema in `gui_agent_loop_core/schema/agent/schema.py`; `.concept/ontology.yml`. |
| Pluggable Backend abstraction (O4) | [PURPOSE.md](../PURPOSE.md) | `gui_agent_loop_core/schema/backend/schema.py` declares `GRADIO`/`STREAMSYNC`; only `GRADIO` is implemented. Active plan: `PLAN-GALC-BACKEND-001` in [ORDER.md](../ORDER.md). |
| Type-safe enumerated Message processing (O5) | [PURPOSE.md](../PURPOSE.md) | `gui_agent_loop_core/schema/message/schema.py`; INV-MSG-001. |

## Dependencies

- The Backend boundary depends on the shared component contract
  (`server_impl_common.py`); adapters depend on that contract, never on each
  other.
- A second Backend adapter is blocked on an owner framework decision and any
  dependency authorization; it is not a prerequisite for any other outcome.
- Core conversation flow, State, and Message outcomes have no external
  dependency and advance through their own Works.

## Revision criteria

Re-evaluate this plan when: the owner changes the repository purpose or a
durable outcome; a Backend framework decision is made; a hard invariant or
canonical term changes in `.concept/`; or published acceptance evidence
contradicts a row above. Otherwise only the evidence column is refreshed.

## Current position

The active plan is `PLAN-GALC-BACKEND-001` (Backend boundary): make the
declared but unimplemented `STREAMSYNC` value fail explicitly. See
[ORDER.md](../ORDER.md) and [GOAL.md](GOAL.md) for the current pointer.
