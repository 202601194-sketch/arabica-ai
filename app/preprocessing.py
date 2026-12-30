import re
from typing import List

_DIACRITICS_RE = re.compile(r"[\u064B-\u065F\u0670]")
_TATWEEL_RE = re.compile(r"\u0640")
_MULTI_SPACE_RE = re.compile(r"\s+")
_TOKEN_RE = re.compile(r"[\u0600-\u06FF]+|[A-Za-z0-9_]+")


def normalize_arabic(text: str) -> str:
    """Normalize Arabic characters, remove diacritics/tatweel, and collapse whitespace."""
    text = _DIACRITICS_RE.sub("", text)
    text = _TATWEEL_RE.sub("", text)
    text = re.sub(r"[إأآا]", "ا", text)
    text = re.sub(r"ى", "ي", text)
    text = re.sub(r"ؤ", "و", text)
    text = re.sub(r"ئ", "ي", text)
    text = re.sub(r"ة", "ه", text)
    return _MULTI_SPACE_RE.sub(" ", text).strip()


def detect_language(text: str) -> str:
    """Detect whether text is primarily Arabic, English, mixed, or unknown."""
    ar_count = len(re.findall(r"[\u0600-\u06FF]", text))
    en_count = len(re.findall(r"[A-Za-z]", text))
    if ar_count == 0 and en_count == 0:
        return "unknown"
    if ar_count > 0 and en_count > 0:
        ratio = min(ar_count, en_count) / max(ar_count, en_count)
        if ratio >= 0.25:
            return "mixed"
    return "ar" if ar_count >= en_count else "en"


def tokenize(text: str) -> List[str]:
    """Extract Arabic and English/alphanumeric tokens."""
    return _TOKEN_RE.findall(text)
