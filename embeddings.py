import random


def get_embedding(text: str) -> list[float]:
    # Optional: you can seed random to get reproducible embeddings for the same text
    # seed = hash(text) % (2**32)
    # random.seed(seed)

    return [random.random() for _ in range(1536)]
