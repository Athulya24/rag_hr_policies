# RAG HR Policies

Small Retrieval-Augmented Generation (RAG) project for answering HR policy questions from a document indexed in Qdrant.

## Architecture

The project is split into two execution paths:

1. Offline ingestion path
- Loads and chunks the source document
- Generates chunk embeddings
- Upserts vectors into Qdrant

2. Online query path
- Embeds user query
- Retrieves top-k chunks from Qdrant
- Builds context and sends prompt to LLM

This separation avoids running ingestion work when launching the online query module.

## Project Layout

- [ingestor/document_prep.py](ingestor/document_prep.py): pure document loading and chunking helpers
- [ingestor/qdrant_indexer.py](ingestor/qdrant_indexer.py): explicit offline indexing entrypoint
- [rag/retriever.py](rag/retriever.py): online retrieval and context builder
- [rag/llm_generate.py](rag/llm_generate.py): online RAG generation entrypoint
- [common/embeddings.py](common/embeddings.py): shared lazy-loaded embedding model utilities
- [common/qdrant.py](common/qdrant.py): shared lazy-loaded Qdrant client and collection constants

## Prerequisites

1. Python 3.12+
2. Qdrant instance (local/cloud)
3. Groq API key

## Environment Variables

Create a .env file in the project root with:

```env
QDRANT_URL=<your_qdrant_url>
QDRANT_API_KEY=<your_qdrant_api_key>
GROQ_API_KEY=<your_groq_api_key>
```

If GROQ_API_KEY is missing, [rag/llm_generate.py](rag/llm_generate.py) prompts for it interactively.

## Install

If you are using the existing virtual environment:

```bash
source .venv/bin/activate
pip install -e .
```

Or install dependencies directly:

```bash
pip install groq python-dotenv qdrant-client requests sentence-transformers
```

## Run

### 1) Offline indexing

Run this first (or whenever source data changes):

```bash
python -m ingestor.qdrant_indexer
```

Expected behavior:
- Creates collection if missing (idempotent)
- Reuses existing collection if present
- Upserts chunk vectors

### 2) Online query generation

```bash
python -m rag.llm_generate
```

Expected behavior:
- Reads from Qdrant
- Retrieves top-k chunks
- Generates answer from retrieved context
- Repeats interactively until you type `q`, `quit`, or `exit`

## Debugging in VS Code

To stop at breakpoints, run via debugger (not plain terminal execution):

1. Open Run and Debug
2. Create/select a Python launch configuration
3. Use module mode with rag.llm_generate
4. Start with F5

Example launch configuration:

```json
{
	"name": "Debug rag.llm_generate",
	"type": "python",
	"request": "launch",
	"module": "rag.llm_generate",
	"console": "integratedTerminal",
	"justMyCode": false
}
```

## Notes

- Do not import modules by relying on side effects for indexing.
- Keep ingestion explicit via [ingestor/qdrant_indexer.py](ingestor/qdrant_indexer.py).
- Keep online serving explicit via [rag/llm_generate.py](rag/llm_generate.py).
- Qdrant client caching is per process. Repeated retrievals in one run reuse a single client, but separate command runs create new client instances.

## Troubleshooting

### Qdrant connection fails

Symptoms:
- Connection errors or timeouts during indexing/retrieval
- Unauthorized errors from Qdrant API

Checks:
1. Verify QDRANT_URL and QDRANT_API_KEY in your .env file.
2. Confirm your Qdrant instance is running and reachable from your machine.
3. If using Qdrant Cloud, confirm the URL includes the correct host and scheme.

### GROQ API key issues

Symptoms:
- Prompt for key every run
- Authentication errors when generating answers

Checks:
1. Set GROQ_API_KEY in .env to avoid repeated prompts.
2. Confirm the key is valid and has access for the selected model.
3. Restart the terminal/debug session after changing environment variables.

### Retrieval returns empty or weak results

Symptoms:
- No relevant chunks found
- Answer says context is insufficient

Checks:
1. Run indexing first: python -m ingestor.qdrant_indexer.
2. Confirm collection has points in indexing logs.
3. Increase top_k in retrieval/generation call.
4. Re-index after changing chunking settings or source document.

### Dimension mismatch errors

Symptoms:
- Upsert/query errors mentioning vector size mismatch

Cause:
- Existing Qdrant collection was created with a different embedding dimension.

Fix:
1. Recreate the collection with the current model dimension.
2. Re-run indexing to repopulate vectors.

### Breakpoints not being hit in VS Code

Symptoms:
- Red dot breakpoint exists but execution does not pause

Checks:
1. Run via debugger (F5), not plain terminal command.
2. Use module launch config with module set to rag.llm_generate.
3. Ensure breakpoint is active (solid red, not hollow).
