import re
# 
try:
    import nltk
    from nltk.corpus import words as nltk_words
    #
    nltk.download("words", quiet=True)
    ENGLISH_WORDS = set(w.lower() for w in nltk_words.words())
    #
except Exception:
    fallback = """
        the be to of and a in that have I it for not on with he as you do at
        this but his by from they we say her she or an will my one all would there
    """
    ENGLISH_WORDS = set(fallback.lower().split())

WORD_PATTERN = re.compile(r"[A-Za-z]+")


def word_ratio(text: str) -> float:
    """Return the ratio of valid English words in text."""
    words = WORD_PATTERN.findall(text)
    if not words:
        return 0.0
    valid = sum(1 for w in words if w.lower() in ENGLISH_WORDS)
    return valid / len(words)


def is_english(text: str, threshold: float = 0.6) -> bool:
    return word_ratio(text) >= threshold


if __name__ == "__main__":
    samples = [
        "This is a valid English sentence.",
        "GOMBLIIG ALUJY DIS ECNY",
    ]
    for s in samples:
        print(f"{s} -> {word_ratio(s):.2f} -> English: {is_english(s)}")
