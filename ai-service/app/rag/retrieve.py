from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

client = QdrantClient("localhost", port=6333)

model = SentenceTransformer("all-MiniLM-L6-v2")

COLLECTION = "freshmart"


def retrieve(question):

    embedding = model.encode(question).tolist()

    results = client.query_points(
        collection_name=COLLECTION,
        query=embedding,
        limit=3
    )

    context = ""

    for point in results.points:
        context += point.payload["text"] + "\n\n"

    return context
