# Usage Guide For Reuse

## Copy Targets In A New Repository
Copy the templates to these exact destinations:
- `.github/copilot-instructions.md` (from `copilot-instructions.template.md`)
- `docs/ai/blueprint.md` (from `blueprint.template.md`)
- `docs/ai/architecture_contract.md` (optional, from `architecture-contract.template.md`)

## Minimal Two-File Mode
- Required:
  - `.github/copilot-instructions.md`
  - `docs/ai/blueprint.md`
- Optional:
  - `docs/ai/architecture_contract.md`

## First-Chat Bootstrap Prompt
Use this exact prompt in the first chat of the new repo:

Read .github/copilot-instructions.md and docs/ai/blueprint.md first. If either file is missing or not aligned with this project type (RAG/chatbot/agentic), ask me to update them before generating code.

## Quick Setup Checklist
1. Replace placeholders in copied docs:
   - `<project_name>`
   - `<vector_db>`
   - `<sql_db>`
   - `<llm_provider>`
   - `<auth_strategy>`
2. Confirm files exist in target paths.
3. Start a new chat and use the bootstrap prompt.
4. Ask the assistant to summarize boundaries before implementation.
5. Verify proposed changes preserve ingestion/serving separation and no import-time side effects.
