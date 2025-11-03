"""
breaker.py

Brute-force Caesar cipher decryption using word ratio or N-gram scoring.
"""

from typing import List, Tuple
from caesar import decrypt
from word_ratio import word_ratio
from ngram_model import build_default_model


def brute_force(
    ciphertext: str,
    strategy: str = "word",
    threshold: float = 0.6,
    top: int = 5
) -> List[Tuple[int, str, float]]:
    """
    Try all 26 Caesar cipher keys and return the best candidates.

    Returns a list of tuples: (key, plaintext, score), sorted best-first.

    strategy:
        'word'  – use word ratio (percentage of English words)
        'ngram' – use N-gram language model scoring
        'mixed' – use both for more accuracy
    """
    candidates = []
    model = build_default_model(3) if strategy in ("ngram", "mixed") else None

    for key in range(26):
        pt = decrypt(ciphertext, key)

        if strategy == "word":
            score = word_ratio(pt)
            if score >= threshold:
                candidates.append((key, pt, score))

        elif strategy == "ngram":
            score = model.score(pt)
            candidates.append((key, pt, score))

        elif strategy == "mixed":
            ngram_score = model.score(pt)
            word_score = word_ratio(pt)
            combined_score = (word_score, ngram_score)
            candidates.append((key, pt, combined_score))

        else:
            raise ValueError(f"Unknown strategy: {strategy}")

    # 
    if strategy in ("word", "ngram"):
        candidates.sort(key=lambda x: x[2], reverse=True)
    else:  
        candidates.sort(key=lambda x: (x[2][0], x[2][1]), reverse=True)

    return candidates[:top]


if __name__ == "__main__":
    ciphertext = "GOMBLIIG ALUJY DIS ECNY"
    results = brute_force(ciphertext, strategy="word", threshold=0.4, top=10)

    for key, plaintext, score in results:
        print(f"key={key:2d}  score={score!s:7}  ->  {plaintext}")