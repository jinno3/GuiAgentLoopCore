# MILESTONES — GuiAgentLoopCore

## Current Milestones

### Work readiness-test-coverage
- **Status**: ready
- **Task**: Run `python3 -m pytest -q` to verify all existing tests pass, then identify and add unit tests for any hard invariant (INV-STATE-001, INV-MSG-001, INV-SESSION-001, INV-AUTO-001, INV-STREAM-001, INV-MESSAGE-001) that lacks test coverage, following the existing test patterns in `tests/gui_agent_loop_core/`.
- **Acceptance**: `python3 -m pytest -q` exits 0 with all tests passing, and every hard invariant listed in `SYSTEM_CONSTITUTION.md` has at least one dedicated test in the `tests/` tree.
