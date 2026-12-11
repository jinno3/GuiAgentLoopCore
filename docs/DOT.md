# DOT — Worker Instructions for GuiAgentLoopCore

## Entry Points

- **AI agents**: Read [AGENTS.md](../AGENTS.md) first for terminology, invariants, and behavioral rules.
- **Continuous work**: [LOOP.md](../LOOP.md) defines the bounded autonomous improvement loop.
- **Goal and plan**: [GOAL.md](GOAL.md) and [MILESTONES.md](MILESTONES.md) in this directory.
- **Purpose**: [PURPOSE.md](../PURPOSE.md) defines mission, scope, and success metrics.
- **Constitution**: [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md) defines non-negotiable principles.

## Available Commands

- **Run tests**: `make test` (runs format, lint, and unittest via pytest)
- **Run tests only**: `python3 -m pytest -q`
- **Format code**: `make format` (isort + black)
- **Lint**: `make lint` (flake8 + mypy)

## Verification Steps

1. Make minimal changes to source or tests.
2. Run `python3 -m pytest -q` — all tests must pass.
3. Run `make lint` — no new lint or type errors.
4. Commit with a conventional commit message.

## Safety Boundaries

- Never violate hard invariants defined in [SYSTEM_CONSTITUTION.md](../SYSTEM_CONSTITUTION.md).
- Never push, force-push, or modify history. Commits stay local; the harness handles landing.
- Never read secrets or credentials. Use mocks for external calls.
- Do not edit files outside this repository.

## Handoff

- Report results in the final output: changed files, verification results, and remaining issues.
- The harness merges and handles CI after the run completes.
