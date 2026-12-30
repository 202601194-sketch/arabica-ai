from collections import Counter
from typing import Dict, List

from app.preprocessing import detect_language, normalize_arabic, tokenize

_POSITIVE_AR = {"ممتاز", "رائع", "جميل", "جيد", "سعيد", "شكرا", "مفيد", "عظيم"}
_NEGATIVE_AR = {"سيء", "فاشل", "مزعج", "حزين", "ضعيف", "مشكلة", "خطا", "رديء"}
_POSITIVE_EN = {"great", "good", "awesome", "excellent", "love", "nice", "helpful", "amazing"}
_NEGATIVE_EN = {"bad", "terrible", "awful", "poor", "hate", "bug", "broken", "issue"}


def analyze_sentiment(text: str) -> Dict[str, object]:
    """Lightweight bilingual lexicon sentiment scoring."""
    norm = normalize_arabic(text).lower()
    tokens = tokenize(norm)
    token_set = set(tokens)

    pos_hits = len(token_set & (_POSITIVE_AR | _POSITIVE_EN))
    neg_hits = len(token_set & (_NEGATIVE_AR | _NEGATIVE_EN))
    score = pos_hits - neg_hits

    if score > 0:
        label = "positive"
    elif score < 0:
        label = "negative"
    else:
        label = "neutral"

    return {
        "label": label,
        "score": score,
        "positive_hits": pos_hits,
        "negative_hits": neg_hits,
    }


def analyze_text(text: str, include_tokens: bool = True) -> Dict[str, object]:
    """Compute language, normalization, stats, and sentiment for a text."""
    language = detect_language(text)
    normalized = normalize_arabic(text)
    tokens = tokenize(normalized)
    freq = dict(Counter(tokens).most_common(10))
    sentiment = analyze_sentiment(text)

    result: Dict[str, object] = {
        "language": language,
        "char_count": len(text),
        "token_count": len(tokens),
        "unique_token_count": len(set(tokens)),
        "top_tokens": freq,
        "sentiment": sentiment,
    }
    if include_tokens:
        result["normalized_text"] = normalized
        result["tokens"] = tokens
    return result


def batch_analyze(texts: List[str], include_tokens: bool = False) -> Dict[str, object]:
    """Analyze a list of texts and return summary counts."""
    items = [analyze_text(t, include_tokens=include_tokens) for t in texts]
    lang_counts = Counter(item["language"] for item in items)
    sentiment_counts = Counter(item["sentiment"]["label"] for item in items)

    return {
        "count": len(items),
        "language_breakdown": dict(lang_counts),
        "sentiment_breakdown": dict(sentiment_counts),
        "results": items,
    }
