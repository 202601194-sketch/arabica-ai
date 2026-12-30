from app.preprocessing import detect_language, normalize_arabic, tokenize


def test_normalize_arabic_removes_diacritics_and_unifies_letters():
    raw = "الْإِسْلَامُ، أَحْمَدُ، مَدْرَسَةٌ، كِتَابِي، مُؤْمِن"
    normalized = normalize_arabic(raw)
    assert normalized == "الاسلام، احمد، مدرسه، كتابي، مومن"


def test_detect_language_ar_en_mixed_unknown():
    assert detect_language("مرحبا بكم في المشروع") == "ar"
    assert detect_language("Hello world from FastAPI") == "en"
    assert detect_language("مرحبا hello world عربى") == "mixed"
    assert detect_language("12345 !!!") == "unknown"


def test_tokenize_extracts_bilingual_tokens():
    tokens = tokenize("أهلاً FastAPI_v1!")
    assert "أهلاً" in tokens
    assert "FastAPI_v1" in tokens
