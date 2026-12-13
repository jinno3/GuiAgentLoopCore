# Repository relations
Repository: GuiAgentLoopCore

## tas-repository-standard
- Status: confirmed
- Relationship: Consumer of the shared repository standard through the AGENTS entry point and pinned commit-guard runner.
- Responsibility: GuiAgentLoopCore owns its product purpose, local work plan, and product rules; tas-repository-standard owns the reusable catalog, maintenance procedure, and standard guard source.
- Canonical sources: GuiAgentLoopCore: `AGENTS.md`, `COMMIT_GUARD.json`; tas-repository-standard: `registry/standards.yaml`, `skills/repository-standard-maintenance/SKILL.md`.
- Change rule: When the standard catalog or maintenance skill changes, inspect this repository's applicability and rerun the pinned `tools/check_agents_wiring.py` against this repository; use the maintenance skill's commit-guard preflight when changing its runner or rules.
- Evidence: GuiAgentLoopCore:AGENTS.md sha256:bd8db6950f53a2bd7b02836f4dff33c9d00ef32fd307e9f9d459e4f1238ca46b
- Evidence: tas-repository-standard:skills/repository-standard-maintenance/SKILL.md sha256:eb0969a13bf90c20929ab61f195bcdcce6aa74e13620b21fb774a80d1bf1f586
## gradio
- Status: confirmed
- Relationship: consumer dependency
- Responsibility: GuiAgentLoopCore owns conversation flow, Agent coordination, and State; its Gradio Backend consumes Gradio's component and event APIs for UI integration.
- Canonical sources: GuiAgentLoopCore:pyproject.toml; GuiAgentLoopCore:gui_agent_loop_core/backend/server_impl_gradio.py; Gradio upstream source was not available in this task's read scope.
- Change rule: when the Gradio dependency or adapter changes, inspect the Backend tests and follow the repository's minimum relevant verification rule in GuiAgentLoopCore:LOOP.md.
- Evidence: GuiAgentLoopCore:pyproject.toml sha256:4a50fba585b3e86196253b5ec22d46ccb7c3d05cdd9bfca75e8fd52e72d2bbfc
- Evidence: GuiAgentLoopCore:gui_agent_loop_core/backend/server_impl_gradio.py sha256:c375a5ae711081db5584352383ac7907fdeb1b01d718c1fef849173256c1ace7
- Evidence: GuiAgentLoopCore:LOOP.md sha256:857573f34a0b367a182d131f6912bef79cb42edb7f13c20e59314021d07f67c3
- Observation: No Gradio peer checkout or peer relation memo was available in the authorized read scope; no upstream contract is inferred.
- Follow-up: [ ] Before changing or adding a Gradio integration, inspect the upstream contract at the selected dependency version and record its revision and affected checks.
