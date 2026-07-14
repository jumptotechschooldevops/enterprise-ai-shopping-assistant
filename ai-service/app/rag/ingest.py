from pathlib import Path
import os
import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from app.rag.embedding import VECTOR_SIZE, create_embedding

QDRANT_URL = os.getenv(
    "QDRANT_URL",
    "http://3.236.114.246:6333",
)

COLLECTION = "freshmart"

client = QdrantClient(
    url=QDRANT_URL,
    timeout=30,
)

print("Connected to Qdrant:", QDRANT_URL)

if client.collection_exists(COLLECTION):
    print("Deleting old collection:", COLLECTION)
    client.delete_collection(COLLECTION)

print("Creating collection:", COLLECTION)

client.create_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(
        size=VECTOR_SIZE,
        distance=Distance.COSINE,
    ),
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DOCUMENTS = PROJECT_ROOT / "documents"

files = list(DOCUMENTS.glob("*.txt"))

if not files:
    raise RuntimeError(
        f"No .txt files were found in {DOCUMENTS}"
    )

points = []

for file in files:
    print("Processing:", file.name)

    text = file.read_text(encoding="utf-8")

    points.append(
        PointStruct(
            id=str(uuid.uuid4()),
            vector=create_embedding(text),
            payload={
                "filename": file.name,
                "text": text,
            },
        )
    )

client.upsert(
    collection_name=COLLECTION,
    points=points,
    wait=True,
)

print("Documents uploaded successfully.")
print("Collection:", COLLECTION)
print("Vectors uploaded:", len(points))
