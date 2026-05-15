# Copilot Instructions Template

Project: <project_name>

## Context Sources (Read First)
- Read `docs/ai/blueprint.md` before generating or editing code.
- If present, align with `docs/ai/architecture_contract.md`.

## Required Boundaries
- Keep offline ingestion and online serving separated.
- Do not introduce import-time side effects (no indexing, downloads, DB writes at import).
- Preserve explicit runtime entrypoints for ingestion and serving paths.
- Preserve stable function/service return shapes across all branches.
- Enforce backend RBAC as source of truth; frontend checks are UX only.

## Implementation Rules
- Follow architecture docs exactly; ask before deviating.
- Keep changes scoped to requested behavior.
- Avoid mixing API handler orchestration with business logic.

## Reuse Placeholders
- vector db: <vector_db>
- sql db: <sql_db>
- llm provider: <llm_provider>
- auth strategy: <auth_strategy>
