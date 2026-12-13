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
