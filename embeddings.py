import random


def get_embedding(text: str) -> list[float]:
    return [random.random() for _ in range(1536)]
