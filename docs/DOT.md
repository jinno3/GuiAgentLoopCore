# DOT.md — GuiAgentLoopCore worker instructions

## Current work

Start from [GOAL](GOAL.md) and its one ready item in [MILESTONES](MILESTONES.md). Follow [AGENTS.md](../AGENTS.md) and [LOOP.md](../LOOP.md); do not select unrelated backlog work.

## Scope and invariants

GuiAgentLoopCore owns conversation flow, state, agent coordination, structured messages, streaming, and backend abstraction. It does not render UI components, execute LLMs, persist sessions, authenticate users, or define network protocols. Preserve the hard invariants in [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md), especially forward-only `State` transitions and the STOP-only AutoChat trigger.

For the current work, inspect `gui_agent_loop_core/core/interpreter_manager.py` and the invariant target `tests/test_state_transitions.py`. Reconcile state ownership so each execution moves forward through INIT → RUNNING → STOP, and cover user input and AutoChat without allowing a stopped execution to move backward. Keep Gradio wiring as a consumer of the core state; do not move state policy into UI rendering.

## Verification and handoff

- Focused check: `poetry run pytest tests/test_state_transitions.py`; expected result is all state-transition regression tests pass.
- Repository suite: `poetry run pytest`; use it for code changes as required by [LOOP](../LOOP.md) and [CONTRIBUTING](../CONTRIBUTING.md).
- Run the standard wiring and commit-guard checks when changing their entry files. The installed `commit-msg` hook checks the staged index against `COMMIT_GUARD.json`.
- For code or document changes, use the registered TAS route: commit this task's changes, push its topic branch, and open a non-draft PR for the normal CI and landing path. Return the PR URL for TAS handoff; do not merge or deploy from the worker.

## Repository references

- [README](../README.md) describes the package and entry points.
- [PURPOSE](../PURPOSE.md) defines product scope; [CONTRIBUTING](../CONTRIBUTING.md) lists development commands.
- [LOOP](../LOOP.md) defines this repository's work and verification flow.
