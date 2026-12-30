from app.analytics import analyze_sentiment, analyze_text, batch_analyze


def test_analyze_sentiment_positive_negative_neutral():
    assert analyze_sentiment("هذا المشروع ممتاز ورائع")["label"] == "positive"
    assert analyze_sentiment("This service is terrible and broken")["label"] == "negative"
    assert analyze_sentiment("النص يحتوي على كلمات عادية")["label"] == "neutral"


def test_analyze_text_structure_and_tokens():
    result = analyze_text("جميل جدا great work", include_tokens=True)
    assert result["language"] == "mixed"
    assert result["token_count"] >= 3
    assert "normalized_text" in result
    assert "tokens" in result


def test_batch_analyze_summary():
    summary = batch_analyze(
        ["ممتاز", "bug found", "نص عادي"],
        include_tokens=False,
    )
    assert summary["count"] == 3
    assert summary["sentiment_breakdown"]["positive"] == 1
    assert summary["sentiment_breakdown"]["negative"] == 1
    assert summary["sentiment_breakdown"]["neutral"] == 1
    assert "tokens" not in summary["results"][0]
