from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from common.embeddings import get_embedder, embed_texts
from common.qdrant import get_qdrant_client, COLLECTION_NAME
from ingestor.document_prep import prepare_chunks, build_chunk_text


def ensure_collection(client: QdrantClient, collection_name: str, dim: int) -> None:
    if not client.collection_exists(collection_name):
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=dim,
                distance=Distance.COSINE,
            ),
        )
        print("Collection created.")
    else:
        print("Collection already exists.")


def build_points(chunks: list[dict], embeddings) -> list[PointStruct]:
    return [
        PointStruct(
            id=idx,
            vector=embedding.tolist(),
            payload={
                "content": chunk["content"],
            },
        )
        for idx, (chunk, embedding) in enumerate(zip(chunks, embeddings))
    ]


def run_indexing() -> None:
    client = get_qdrant_client()
    embedder = get_embedder()

    chunks = prepare_chunks()
    chunk_texts = [build_chunk_text(chunk) for chunk in chunks]
    embeddings = embed_texts(chunk_texts)
    dim = embedder.get_sentence_embedding_dimension()

    ensure_collection(client, COLLECTION_NAME, dim)

    points = build_points(chunks, embeddings)
    result = client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True,
    )
    print(f"Indexed {len(points)} points - status: {result.status}")

    info = client.get_collection(COLLECTION_NAME)
    print(f"Points     : {info.points_count}")
    print(f"Dimensions : {info.config.params.vectors.size}")


if __name__ == "__main__":
    run_indexing()