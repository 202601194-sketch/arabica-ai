from app.evaluation import evaluate_sentiment


def test_evaluate_sentiment_empty():
    report = evaluate_sentiment([])
    assert report["total"] == 0
    assert report["correct"] == 0
    assert report["accuracy"] == 0.0
    assert report["details"] == []


def test_evaluate_sentiment_accuracy_and_details():
    samples = [
        {"text": "هذا العمل ممتاز", "expected_label": "positive"},
        {"text": "This bug is terrible", "expected_label": "negative"},
        {"text": "جملة عادية بدون مشاعر", "expected_label": "neutral"},
    ]
    report = evaluate_sentiment(samples)
    assert report["total"] == 3
    assert report["correct"] == 3
    assert report["accuracy"] == 1.0
    assert len(report["details"]) == 3
    assert all(row["correct"] for row in report["details"])
