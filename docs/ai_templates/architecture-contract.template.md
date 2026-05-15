# Architecture Contract Template

Project: <project_name>

## Principle Set
- Offline ingestion and online serving are separate execution paths.
- No heavy import-time side effects (no indexing, network fetch, or DB writes at import).
- Shared clients/models are lazily initialized and cached per process.
- Retriever remains pure: embed query, query vector DB (<vector_db>), apply score threshold, return chunks.
- Function/service return contracts are consistent across all branches.
- Backend authorization (using <auth_strategy>) is enforced server-side and is authoritative.

## Supporting Placeholders
- sql db: <sql_db>
- llm provider: <llm_provider>
