from typing import Dict, Iterable, List

from app.analytics import analyze_sentiment


def evaluate_sentiment(samples: Iterable[Dict[str, str]]) -> Dict[str, object]:
    """Evaluate lexicon sentiment predictions against labeled samples."""
    rows = list(samples)
    if not rows:
        return {"total": 0, "correct": 0, "accuracy": 0.0, "details": []}

    correct = 0
    details: List[Dict[str, object]] = []

    for row in rows:
        text = row["text"]
        expected = row["expected_label"]
        predicted = str(analyze_sentiment(text)["label"])
        is_match = predicted == expected
        if is_match:
            correct += 1
        details.append(
            {
                "text": text,
                "expected": expected,
                "predicted": predicted,
                "correct": is_match,
            }
        )

    accuracy = round(correct / len(rows), 4)
    return {
        "total": len(rows),
        "correct": correct,
        "accuracy": accuracy,
        "details": details,
    }
