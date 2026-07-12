from pathlib import Path
import uuid

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

# -------------------------------------
# Connect to Qdrant
# -------------------------------------

client = QdrantClient(host="localhost", port=6333)

COLLECTION = "freshmart"

# -------------------------------------
# Load Embedding Model
# -------------------------------------

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded.")

# -------------------------------------
# Create Collection if it doesn't exist
# -------------------------------------

if not client.collection_exists(COLLECTION):

    print(f"Creating collection: {COLLECTION}")

    client.create_collection(
        collection_name=COLLECTION,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE,
        ),
    )

else:

    print(f"Collection '{COLLECTION}' already exists.")

# -------------------------------------
# Locate Documents Folder
# -------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DOCUMENTS = PROJECT_ROOT / "documents"

print("\nProject Root:")
print(PROJECT_ROOT)

print("\nDocuments Folder:")
print(DOCUMENTS)

files = list(DOCUMENTS.glob("*.txt"))

print("\nFiles Found:")

for f in files:
    print("-", f.name)

if len(files) == 0:
    raise Exception("No .txt files found inside documents folder!")

# -------------------------------------
# Generate Embeddings
# -------------------------------------

points = []

for file in files:

    print(f"\nProcessing {file.name}")

    text = file.read_text(encoding="utf-8")

    embedding = model.encode(text).tolist()

    points.append(
        PointStruct(
            id=str(uuid.uuid4()),
            vector=embedding,
            payload={
                "filename": file.name,
                "text": text,
            },
        )
    )

print(f"\nCreated {len(points)} vectors.")

# -------------------------------------
# Upload to Qdrant
# -------------------------------------

client.upsert(
    collection_name=COLLECTION,
    points=points,
)

print("\n✅ Documents uploaded successfully!")
print(f"Collection: {COLLECTION}")
print(f"Vectors Uploaded: {len(points)}")
