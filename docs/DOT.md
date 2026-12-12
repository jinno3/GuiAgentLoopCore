# DOT.md — Worker Instructions for GuiAgentLoopCore

> Canonical worker guidance for the GuiAgentLoopCore repository. Derived from PURPOSE.md, AGENTS.md, LOOP.md, and SYSTEM_CONSTITUTION.md.

## Scope

GuiAgentLoopCore provides the core logic for bridging GUI frameworks and LLM agents, managing conversation flow, agent interactions, and state control. This repository does NOT handle UI rendering, LLM execution, session storage, authentication, or network protocols.

## Entry Points

| Role | File |
|------|------|
| AI work entry point | `AGENTS.md` |
| Continuous work loop | `LOOP.md` |
| System invariants | `SYSTEM_CONSTITUTION.md` |
| Project purpose | `PURPOSE.md` |
| Current goal | `docs/GOAL.md` |
| Work milestones | `docs/MILESTONES.md` |

## Available Commands

- Run tests: `python3 -m pytest -q`
- Run commit guard preflight: `python3 tools/commit_guard.py`
- Install commit-msg hook: `python3 tools/commit_guard.py --install`
- Verify AGENTS.md wiring: `python3 tools/check_agents_wiring.py .` (from the pinned skill source, not copied here)

## Verification Steps

1. Run `python3 -m pytest -q` to verify all tests pass.
2. Run `python3 tools/commit_guard.py` to check commit guard rules against the index.
3. Ensure the working tree is clean after committing changes.

## Safety Boundaries

- State transitions are monotonic: STATE_INIT → STATE_RUNNING → STATE_STOP (INV-STATE-001).
- Message types are restricted to the defined enumeration (INV-MSG-001).
- No direct LLM execution, UI rendering, or network protocol definition.
- No commits to the default branch directly; use the TAS PR route.
- Commit guard rules are enforced via `tools/commit_guard.py` and `COMMIT_GUARD.json`.

## Handoff

Publish changes via a non-draft PR on a `tas/auto/skill-*` branch. The existing TAS merge scope handles landing. Do not merge directly.

## Shared Standard

This repository follows the TAS shared repository standard. See `tas-repository-standard` `registry/standards.yaml` for the catalog and the `repository-standard-maintenance` skill for the enforcement path.
