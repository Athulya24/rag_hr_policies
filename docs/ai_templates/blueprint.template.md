# Production Blueprint Template

Project: <project_name>

## Technology Placeholders
- vector db: <vector_db>
- sql db: <sql_db>
- llm provider: <llm_provider>
- auth strategy: <auth_strategy>

## Folder Structure (FastAPI + Next.js)
```text
apps/
  api/
    app/
      main.py
      core/
        settings.py
        security.py
        logging.py
      deps/
        auth.py
        db_postgres.py
        db_vector.py
      routers/
        auth.py
        chat.py
        admin_users.py
        admin_roles.py
        health.py
      schemas/
        auth.py
        chat.py
        admin.py
      services/
        rag_service.py
        retrieval_service.py
        generation_service.py
        user_service.py
        role_service.py
      repositories/
        user_repo.py
        role_repo.py
        document_repo.py
      db/
        postgres/
          session.py
          models/
            user.py
            role.py
            user_role.py
        vector/
          client.py
          collections.py
          search.py
      ingestion/
        docling_loader.py
        chunker.py
        embedder.py
        index_job.py
      workers/
        ingest_worker.py
      tests/
        unit/
        integration/
  web/
    nextjs-app/
infra/
  migrations/
docs/
  ai/
```

## Separation of Concerns
- Routers: request/response orchestration only.
- Services: business logic and cross-component orchestration.
- Repositories: data access for SQL entities.
- Schemas: API contracts and validation.
- Ingestion: offline parse/chunk/embed/upsert workflows.
- Workers: asynchronous ingestion and long-running jobs.
- DB adapters: vendor-specific client setup and query wrappers.

## Minimal FastAPI Dependency Wiring
- App lifespan/startup initializes and stores shared clients in app state:
  - vector db client
  - llm client
  - embedding model/client
  - postgres engine and session factory
- Request-scoped dependencies provide:
  - DB session per request
  - auth context/current user
- Services consume app-state shared clients plus request-scoped dependencies.

## Two-DB Design Guidance
- Vector DB (<vector_db>): semantic retrieval/index search only.
- SQL DB (<sql_db>): users, roles, admin metadata, audit, app relational data.
- Link records via stable IDs (for example document_id, tenant_id, user_id).

## Operational Basics
- Health checks: API liveness/readiness + SQL DB + vector DB checks.
- Migrations: versioned SQL migrations in infra/migrations.
- Structured logging: request IDs, correlation IDs, service-level events.
- Environment-driven settings: central config module loading env vars once.
