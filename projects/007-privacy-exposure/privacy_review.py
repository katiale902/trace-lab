"""Bounded text privacy review; report categories/counts, never matched values."""
import re

MAX_CHARS = 65536
RULES = (
    ("email", re.compile(r"(?<![\w.+-])[\w.+-]{1,64}@[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63}){1,5}(?![\w.-])")),
    ("us_phone_shape", re.compile(r"(?<![\w\d])(?:\+1[ .-]?)?(?:\([2-9][0-9]{2}\)|[2-9][0-9]{2})[ .-]?[2-9][0-9]{2}[ .-]?[0-9]{4}(?![\w\d])")),
    ("ssn_shape", re.compile(r"(?<![\w\d])[0-9]{3}-[0-9]{2}-[0-9]{4}(?![\w\d])")),
    ("possible_card", re.compile(r"(?<![\w\d])(?:[0-9][ -]?){12,18}[0-9](?![\w\d])")),
    ("possible_credential", re.compile(r"\b(?:api[_ -]?key|access[_ -]?token|password|secret)\s*[:=]\s*[^\s,;]{4,128}", re.IGNORECASE)),
)

def luhn(candidate):
    digits = [int(c) for c in candidate if c in "0123456789"]
    if not 13 <= len(digits) <= 19 or len(set(digits)) == 1:
        return False
    total = 0
    for i, n in enumerate(reversed(digits)):
        if i % 2:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0

def review_text(text):
    if not isinstance(text, str) or len(text) > MAX_CHARS:
        raise ValueError("Expected bounded plain text")
    counts = {}
    for label, pattern in RULES:
        count = sum(1 for match in pattern.finditer(text)
                    if label != "possible_card" or luhn(match.group()))
        if count:
            counts[label] = count
    return {"categories": counts, "review_needed": bool(counts),
            "limitations": "Heuristic matches only; absence of matches does not establish safety. Categories can overlap."}
