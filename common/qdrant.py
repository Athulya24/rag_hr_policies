from functools import lru_cache
import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient

COLLECTION_NAME = "docs"


@lru_cache(maxsize=1)
def get_qdrant_client() -> QdrantClient:
    """Create and cache one Qdrant client per process."""
    load_dotenv()
    return QdrantClient(
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY"),
    )
