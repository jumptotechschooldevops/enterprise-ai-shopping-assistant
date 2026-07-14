import hashlib
import math
import re

VECTOR_SIZE = 384


def create_embedding(text: str) -> list[float]:
    """
    Create a small deterministic text vector without Torch,
    Transformers, or SentenceTransformers.
    """

    tokens = re.findall(r"[a-z0-9]+", text.lower())

    # Add simple two-word phrases for better matching.
    features = tokens + [
        f"{tokens[index]}_{tokens[index + 1]}"
        for index in range(len(tokens) - 1)
    ]

    vector = [0.0] * VECTOR_SIZE

    for feature in features:
        digest = hashlib.sha256(feature.encode("utf-8")).digest()

        index = int.from_bytes(digest[:4], "big") % VECTOR_SIZE
        sign = 1.0 if digest[4] % 2 == 0 else -1.0

        vector[index] += sign

    magnitude = math.sqrt(sum(value * value for value in vector))

    if magnitude > 0:
        vector = [value / magnitude for value in vector]

    return vector
