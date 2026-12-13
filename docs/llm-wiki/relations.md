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
