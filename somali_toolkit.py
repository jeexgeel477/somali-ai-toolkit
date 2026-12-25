"""Small dependency-free Somali text utilities."""
import re
import unicodedata
from collections import Counter


def normalize(text: str) -> str:
    """Normalize Unicode and whitespace without changing spelling."""
    return ' '.join(unicodedata.normalize('NFC', text).split())


def tokenize(text: str) -> list[str]:
    """Extract words, retaining internal apostrophes."""
    return re.findall(r"[^\W\d_]+(?:['’][^\W\d_]+)*", normalize(text), re.UNICODE)


def word_frequency(text: str) -> dict[str, int]:
    return dict(Counter(word.casefold() for word in tokenize(text)))


def summary_prompt(text: str) -> str:
    return 'Qoraalka soo socda si kooban ugu soo koob Af-Soomaali. Ha ku darin xog aan ku jirin qoraalka.\n\n' + text
