"""
ngram_model.py

A simple, self-contained N-gram language model for English text scoring.
You can later improve it by training on larger corpora.
"""

import math
from collections import Counter
from typing import Dict, Iterable


class NGramModel:
    def __init__(self, n: int = 3):
        self.n = n
        self.counts: Dict[str, int] = Counter()
        self.total = 0

    def _normalize(self, text: str) -> str:
        return ''.join(ch.lower() for ch in text if ch.isalpha())

    def train(self, texts: Iterable[str]):
        """Train the model on iterable texts."""
        for text in texts:
            clean = self._normalize(text)
            for i in range(len(clean) - self.n + 1):
                gram = clean[i:i + self.n]
                self.counts[gram] += 1
                self.total += 1

    def score(self, text: str, floor: float = -12.0) -> float:
        """
        Return a log-probability-like score for the text using
        add-one smoothing to avoid zero probabilities.
        """
        clean = self._normalize(text)
        if len(clean) < self.n:
            return floor * len(clean)

        score = 0.0
        vocab_size = max(1, len(self.counts))
        for i in range(len(clean) - self.n + 1):
            gram = clean[i:i + self.n]
            count = self.counts.get(gram, 0) + 1
            prob = count / (self.total + vocab_size)
            score += math.log(prob)
        return score


def build_default_model(n: int = 3) -> NGramModel:
    """Build a small English-trained N-gram model using built-in words."""
    from word_ratio import ENGLISH_WORDS  
    model = NGramModel(n)
    model.train(ENGLISH_WORDS)
    return model


if __name__ == "__main__":
    model = build_default_model(3)
    print("Example score:", model.score("This is a test"))
