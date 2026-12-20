# GuiAgentLoopCore — Short-Term Plan

Durable overall plan (outcomes, dependencies, evidence, revision criteria):
[docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md). This file keeps the
short-term outcomes, priorities, constraints, and Plan IDs for the current
execution wave.

Plan reviewed: 2026-12-12. Baseline: `f05516587602659a9e8b2cd9267685e3c613436f`.

## Purpose and boundaries

GuiAgentLoopCore provides core logic that lets GUI Backends work with LLM Agents,
while centralizing conversation flow, Agent interactions, and State control
([PURPOSE.md](PURPOSE.md)). This plan advances the existing repository purpose;
it does not select or change an upstream business goal.

- Business reference: none. The authorized task input supplied no `business_id`,
  `business_activity_id`, or business-goal revision, so this plan starts from
  the repository purpose.
- In scope: the `Backend` type and component boundary, its concrete adapters,
  and evidence that those adapters preserve the core conversation contract.
- Out of scope: UI rendering in the core, direct LLM execution, session storage,
  authentication, network protocols, adding an unapproved framework dependency,
  and launching a worker or changing TAS execution gates.
- Governing sources: [AGENTS.md](AGENTS.md), [LOOP.md](LOOP.md),
  [SYSTEM_CONSTITUTION.md](SYSTEM_CONSTITUTION.md), and [PURPOSE.md](PURPOSE.md).

## Plan identity and scope

- **Plan ID**: `PLAN-GALC-BACKEND-001`
- **Plan Ref**: [Backend integration milestone](docs/MILESTONES.md#milestone-backend-boundary)
- **Plan key**: repository purpose + `PLAN-GALC-BACKEND-001` (no business IDs were supplied).
- **Re-evaluate when**: the owner changes the Backend objective or scope; the
  declared Backend values, shared component contract, or their acceptance
  evidence changes; or a current work item is accepted or rejected.
- **Reuse rule**: preserve this Plan ID and unaffected Work IDs. Reassess only
  the affected Backend node and its dependent work.

## Current evidence

| Responsibility | Source evidence at the baseline | Observed state |
|---|---|---|
| Backend values | `gui_agent_loop_core/schema/backend/schema.py` | `GRADIO` and `STREAMSYNC` are declared. |
| Shared UI component creation | `gui_agent_loop_core/backend/server_impl_common.py` | Component variables are initialized only for `GRADIO`; there is no explicit unsupported-value error path. |
| Concrete server integration | `gui_agent_loop_core/backend/server_impl_gradio.py` and `gui_agent_loop_core/backend/sandbox/sandbox_server_impl_gradio.py` | Both call the shared component helper with `GRADIO`. |
| Backend acceptance evidence | `tests/gui_agent_loop_core/backend/test_server_impl_gradio.py`, `tests/gui_agent_loop_core/backend/test_gradio_integration.py`, `tests/gui_agent_loop_core/backend/test_gradio_ui_integration.py` | Tests exercise the Gradio implementation; no `STREAMSYNC` use was found in the code or tests. |
| Independent active work | Open PR #5, observed 2026-12-12 | Its stated work is hard-invariant test coverage; this plan targets the separate Backend boundary and must recheck the PR before work begins. |

The immediate implementation is bounded: make the existing shared helper
reject the declared but unimplemented `STREAMSYNC` value explicitly, while
preserving `GRADIO`. This closes an undefined-behavior path without claiming
that a second framework is supported or adding a dependency.

## Outcome stages

| Stage | User-facing outcome | Required evidence | Entry condition |
|---|---|---|---|
| Explicit unsupported-value handling | Calling the shared helper with a declared but unimplemented Backend fails with a deliberate error; the existing Gradio path remains intact. | A focused regression test for `STREAMSYNC` and the existing Gradio component tests pass. | The ready Work in [MILESTONES](docs/MILESTONES.md). |
| Additional Backend | A second adapter preserves the common component contract without changing core conversation behavior. | Adapter tests prove supported component creation and explicit handling of unsupported values. | The owner selects the framework and permits any needed dependency; no such decision is supplied now. |

## Current execution wave

The only ready Work is `WP-GALC-BACKEND-001`; its `Plan Ref`, bounded inputs,
acceptance evidence, and dependency are in [MILESTONES.md](docs/MILESTONES.md).
The linked [GOAL](docs/GOAL.md) selects that Work. The [Dot instructions](docs/DOT.md)
describe a future execution only; they do not start a worker or alter any TAS gate.
