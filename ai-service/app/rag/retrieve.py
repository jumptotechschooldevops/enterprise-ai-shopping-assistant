import os

from qdrant_client import QdrantClient

from app.rag.embedding import create_embedding

QDRANT_URL = os.getenv(
    "QDRANT_URL",
    "http://172.31.66.252:6333",
)

COLLECTION = "freshmart"

client = QdrantClient(
    url=QDRANT_URL,
    timeout=10,
)


def retrieve(question: str) -> str:
    embedding = create_embedding(question)

    results = client.query_points(
        collection_name=COLLECTION,
        query=embedding,
        limit=3,
    )

    context_parts = []

    for point in results.points:
        text = point.payload.get("text")

        if text:
            context_parts.append(text)

    return "\n\n".join(context_parts)
