import random

words = [
    "hello",
    "world",
    "python",
    "programming",
    "language",
    "computer",
    "science",
    "mathematics",
    "algorithm",
    "data",
    "structure",
    "analysis",
    "complexity",
    "problem",
    "solving",
    "solution",
    "code",
]


def get_random_word() -> str:
    return random.choice(words)
