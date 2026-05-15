from common.embeddings import embed_query
from common.qdrant import get_qdrant_client, COLLECTION_NAME


def retrieve(
    query: str,
    top_k: int = 5,
    score_threshold: float = 0.45,
) -> list[dict]:
    """
    Embed the query and return the top-k most similar chunks.

    Args:
        query          : User's question.
        top_k          : Number of chunks to return.
        score_threshold: Minimum similarity score required for a hit.
    """
    query_vector = embed_query(query).tolist()
    client = get_qdrant_client()

    hits = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        score_threshold=score_threshold,
        with_payload=True,
    )

    return [{**hit.payload, "score": round(hit.score, 4)} for hit in hits.points]

def build_context(retrieved_chunks: list[dict]) -> str:
    parts = []
    for i, chunk in enumerate(retrieved_chunks, 1):
        parts.append(f"[Source {i}]\n{chunk['content']}")
    return "\n\n---\n\n".join(parts)