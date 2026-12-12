# MILESTONES.md — GuiAgentLoopCore Work Milestones

## Work Items

### Work w-invariant-test-coverage
- Status: ready
- Task: Add automated tests covering all hard invariants defined in SYSTEM_CONSTITUTION.md (INV-STATE-001, INV-SESSION-001, INV-MSG-001, INV-AUTO-001, INV-STREAM-001, INV-MESSAGE-001, INV-STATE-002, INV-BACKEND-001, INV-SESSION-002, INV-CONNECTOR-001, INV-CONVERTER-001). Each invariant must have at least one test that verifies compliance and one that verifies violation detection.
- Acceptance: `python3 -m pytest -q` passes with all new invariant tests included and all pre-existing tests still passing. Coverage report shows each hard invariant referenced by at least one test case.
