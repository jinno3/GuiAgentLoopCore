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
# Dot — GuiAgentLoopCore Backend Boundary Worker Instructions

## Assignment

This instruction file describes how an existing authorized worker would execute
the current Work after TAS admits it. It does not launch Dot, add a daemon, or
grant new permissions.

- Current goal: [GOAL.md](GOAL.md)
- Current Work and acceptance: [MILESTONES.md](MILESTONES.md#work-wp-galc-backend-001)
- Long-term plan: [ORDER.md](../ORDER.md)
- Repository purpose and constraints: [PURPOSE.md](../PURPOSE.md), [AGENTS.md](../AGENTS.md), [LOOP.md](../LOOP.md), and [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md)
- Target Plan ID: `PLAN-GALC-BACKEND-001`
- Target Work ID: `WP-GALC-BACKEND-001`

## Fixed scope and authority

Work only on the Work ID selected by `GOAL.md`. For the current Work, inspect
`gui_agent_loop_core/schema/backend/schema.py`,
`gui_agent_loop_core/backend/server_impl_common.py`, and
`tests/gui_agent_loop_core/backend/test_server_impl_gradio.py`. Change only the
unsupported-value branch in the shared helper and its focused regression test,
plus the linked plan-state updates required by Acceptance. Preserve the
`GRADIO` path. Do not add dependencies, change public business content, or edit
other repositories.

The mission is to make a declared but unimplemented Backend fail explicitly.
Keep the repository purpose and invariants fixed. No business reference was
provided; do not invent one. Do not choose an unapproved GUI framework or
dependency. The current task provisions a future work plan only: do not start
a worker, ordinary development task, cron, daemon, or notification route.

Commits and publication must use the task's explicitly authorized route and
the repository's existing LOOP/TAS gates. This instruction does not grant
default-branch push, force-push, merge, release, deployment, or external-send
authority. Never bypass disabled/paused, global-pause, host, budget, or other
execution gates.

## Startup and resume

1. Read the current time and verify the current main, open PRs, and any existing
   task evidence. Do not rely on the baseline's open-PR observation if it changed.
2. Confirm that `GOAL.md` points to this Work, that the Work is still unique and
   `Status: ready`, and that its Plan Ref is `PLAN-GALC-BACKEND-001`.
3. Recheck the listed code and tests. Separate declared values from implemented
   behavior; do not infer support from an enum member or architecture prose.
4. Implement the explicit unsupported-Backend error and focused regression test
   specified by the Work. Keep a future second-framework choice outside this
   Work unless an authorized owner decision supplies it.

## Work loop and reports

Use one focused work unit of about 30 minutes, including verification. This is
an estimate, not a run limit. Use the environment timezone, `Asia/Tokyo`, unless
the authorized task specifies another. At startup, after each result, and no
later than 30 minutes after the previous report, provide:

```text
結果報告：［YYYY-MM-DD HH:MM Asia/Tokyo］WP-GALC-BACKEND-001［done/未達/waiting/not_needed］。
成果または失敗、変更、検証、残る障害。
次のタスク：Work IDと、満たす条件。
完了報告予定時刻：YYYY-MM-DD HH:MM Asia/Tokyo。
```

Check the report deadline before and after tool calls. Use an existing async job
for long work and keep each blocking wait to 60 seconds or less. Do not kill a
job just to report. If a correctable cause needs retrying, change its input or
approach; after three attempts, record the blocker and move only to independent
ready work. Do not treat CI or owner waiting as completed acceptance.

## Verification and state updates

- Run the focused Backend test covering `STREAMSYNC` and the existing Gradio
  component tests. Use the repository's configured test command for broader
  verification when required by `LOOP.md`; do not claim a broader suite ran if
  it did not.
- Review the diff for preservation of the `GRADIO` path, Plan/Work ID
  uniqueness, the single GOAL pointer, the ready Work's exact
  `Status`/`Task`/`Acceptance` fields, and absence of unexpanded template tokens.
- Preserve the accepted evidence and decision in the existing plan documents;
  do not create a runtime ledger or copy raw logs into Markdown.
- When WP-001 is accepted, update the affected plan node and dependent Work only.
  On that same commit, make the concrete next Work ready and move the one GOAL
  pointer to it; mark an unnecessary conditional Work `not_needed` with the
  owner decision that made it unnecessary. Keep unrelated Work IDs stable.
- If WP-002 is still waiting on a framework choice when WP-001 is accepted,
  create a bounded, ready decision-preparation Work using only the candidates
  already named in `ARCHITECTURE.md`. Its output must compare compatibility with
  the current Python Backend boundary, dependency impact, and test surface, then
  state a recommendation and the exact owner decision needed. Keep adapter
  implementation waiting until that decision exists; do not let readiness go
  empty while this preparation is actionable.
- If owner input is needed, complete the bounded evidence packet first and keep
  only the dependent implementation waiting. Do not leave the readiness task
  empty or make an unsupported product decision.

## Stop conditions

Stop this Work when its Acceptance is verified, when the owner explicitly stops
or changes it, or when a specific authority/resource blocker prevents every
useful in-scope action. Report waiting separately from done and state the exact
resume condition. A PR, CI wait, or report deadline alone does not complete the
Work. This file does not guarantee that a stopped runtime will restart or that
future reports will be sent automatically.
