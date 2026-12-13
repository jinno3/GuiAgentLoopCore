# MILESTONES

## Goal: Enforce monotonic Interpreter state transitions

### Evidence and scope

- `PURPOSE.md` objective O2 requires predictable state transitions; its short-term direction calls for test coverage of hard invariants.
- `.concept/invariants.yml` declares `INV-STATE-001` as hard and points to `tests/test_state_transitions.py`, which is absent at the target revision.
- `gui_agent_loop_core/core/interpreter_manager.py` sets `STATE_RUNNING` in `chat()` and `auto_chat()` and `STATE_STOP` after processing; `change_state_running()` also assigns `STATE_RUNNING` unconditionally.
- Existing tests only mock `change_state_running()` in `tests/gui_agent_loop_core/backend/test_server_impl_gradio.py`; they do not exercise the transition sequence.

### Work WP-STATE-001

Status: ready
Task: Reconcile `InterpreterManager` state ownership with hard invariant `INV-STATE-001`; implement forward-only transitions for each execution while preserving the STOP-only AutoChat trigger, and add regression tests at the invariant's declared `tests/test_state_transitions.py` path.
Acceptance: `poetry run pytest tests/test_state_transitions.py` passes with tests covering INIT → RUNNING → STOP for user input and AutoChat, plus attempts to move a stopped execution backward; the full `poetry run pytest` suite passes.
# GuiAgentLoopCore — Backend Boundary Milestones

Plan baseline: `f05516587602659a9e8b2cd9267685e3c613436f` (reviewed 2026-12-12).
Long-term plan: [ORDER.md](../ORDER.md). Purpose and constraints: [PURPOSE.md](../PURPOSE.md),
[AGENTS.md](../AGENTS.md), and [LOOP.md](../LOOP.md).
Worker instructions: [DOT.md](DOT.md).

## Plan ID and Work ID

| Plan ID | Plan node | Work ID | Plan Ref |
|---|---|---|---|
| `PLAN-GALC-BACKEND-001` | [Backend boundary](../ORDER.md#plan-identity-and-scope) | `WP-GALC-BACKEND-001` | `PLAN-GALC-BACKEND-001` |
| `PLAN-GALC-BACKEND-001` | [Selected adapter](../ORDER.md#outcome-stages) | `WP-GALC-BACKEND-002` | `PLAN-GALC-BACKEND-001` |

## Architecture and ownership

| Path or interface | Responsibility | Evidence at the plan baseline |
|---|---|---|
| `gui_agent_loop_core/schema/backend/schema.py` | Declares Backend values and GUI component names. | `GuiBackendType` declares `GRADIO` and `STREAMSYNC`. |
| `gui_agent_loop_core/backend/server_impl_common.py` | Creates components shared by a Backend adapter. | Only the `GRADIO` branch initializes the component values before use. |
| `gui_agent_loop_core/backend/server_impl_gradio.py` | Creates and launches the Gradio interface. | Calls the shared helper with `GRADIO`. |
| `gui_agent_loop_core/backend/sandbox/sandbox_server_impl_gradio.py` | Provides the Gradio sandbox server path. | Also calls the shared helper with `GRADIO`. |
| `tests/gui_agent_loop_core/backend/` | Verifies the current Backend integration. | Existing tests cover Gradio paths; no `STREAMSYNC` test or caller was found. |

## Milestone Backend Boundary

**Outcome**: Every declared Backend value has a documented, testable support disposition.

| Work ID | Outcome | Completion gate | Planned active time |
|---|---|---|---|
| `WP-GALC-BACKEND-001` | Explicit failure for the declared but unimplemented `STREAMSYNC` value, with Gradio behavior preserved. | A focused regression test proves the unsupported-value error; existing Gradio component tests pass. | About 30 minutes, including focused verification. |
| `WP-GALC-BACKEND-002` | A second supported Backend, if the owner later selects one. | The chosen adapter preserves the shared component contract and has focused tests; otherwise this conditional Work is `not_needed` with the owner decision as evidence. | Estimate after a framework and dependency are authorized. |

### Dependency graph

`WP-GALC-BACKEND-001` has no external dependency. `WP-GALC-BACKEND-002` remains
waiting until an owner decision identifies a second framework and permits any
needed dependency. If no second Backend is selected, record WP-002 as
`not_needed` with that decision as evidence.

## Work cards

### Work WP-GALC-BACKEND-001
Status: ready
Task: In `gui_agent_loop_core/backend/server_impl_common.py`, add an explicit `NotImplementedError` for the declared but unimplemented `GuiBackendType.STREAMSYNC`; add a focused regression test in `tests/gui_agent_loop_core/backend/test_server_impl_gradio.py`. Preserve the existing `GRADIO` behavior. Do not add a framework dependency or change unrelated code.
Acceptance: The regression test proves `STREAMSYNC` raises `NotImplementedError` with a clear unsupported-Backend message before component callbacks are used; existing Gradio component tests pass; code review confirms the `GRADIO` branch is unchanged and no dependency or execution gate changed. Update this Work and the single GOAL pointer only with the verified result.

### Work WP-GALC-BACKEND-002
Status: waiting
Task: If the owner later selects a second GUI framework and authorizes any required dependency, implement its smallest adapter using the common component contract. If no second Backend is selected, prepare a concise evidence-based `not_needed` closure instead of adding a dependency.
Acceptance: For an authorized framework, the adapter returns the declared component keys and focused tests cover its supported path and unsupported-value behavior; otherwise the owner decision and reason are recorded and this Work is `not_needed`. Core conversation flow remains unchanged.
