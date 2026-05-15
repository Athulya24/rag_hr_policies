from functools import lru_cache

from sentence_transformers import SentenceTransformer

EMBEDDING_MODEL = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_embedder() -> SentenceTransformer:
    """Create and cache the embedding model once per process."""
    return SentenceTransformer(EMBEDDING_MODEL)


def embed_texts(texts: list[str]):
    return get_embedder().encode(texts, show_progress_bar=True)


def embed_query(text: str):
    return get_embedder().encode(text)
