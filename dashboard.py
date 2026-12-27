import os
import requests
import streamlit as st

API_URL = os.getenv("ARABICA_API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="Arabica AI Dashboard", layout="wide")
st.title("Arabica AI — Multilingual NLP Dashboard")
st.caption(f"Connected API: {API_URL}")

tab_analyze, tab_batch, tab_health = st.tabs(["Analyze Text", "Batch Analysis", "Health & Metrics"])

with tab_analyze:
    text = st.text_area("Enter Arabic or English text", height=140, placeholder="اكتب نصاً عربياً أو إنجليزياً هنا...")
    col1, col2 = st.columns(2)
    with col1:
        include_tokens = st.checkbox("Include tokens", value=True)
    with col2:
        use_hf = st.checkbox("Prefer Hugging Face (if enabled on server)", value=False)

    if st.button("Analyze", type="primary"):
        if not text.strip():
            st.warning("Please enter some text first.")
        else:
            try:
                resp = requests.post(
                    f"{API_URL}/analyze",
                    json={"text": text, "include_tokens": include_tokens, "use_hf": use_hf},
                    timeout=30,
                )
                resp.raise_for_status()
                data = resp.json()
                st.json(data)
            except Exception as exc:
                st.error(f"Request failed: {exc}")

with tab_batch:
    raw_lines = st.text_area("One text per line", height=160)
    if st.button("Run Batch"):
        items = [line.strip() for line in raw_lines.splitlines() if line.strip()]
        if not items:
            st.warning("Please enter at least one non-empty line.")
        else:
            try:
                resp = requests.post(
                    f"{API_URL}/batch-analyze",
                    json={"texts": items, "include_tokens": False},
                    timeout=60,
                )
                resp.raise_for_status()
                st.json(resp.json())
            except Exception as exc:
                st.error(f"Batch request failed: {exc}")

with tab_health:
    if st.button("Refresh Health"):
        try:
            health = requests.get(f"{API_URL}/health", timeout=10).json()
            metrics = requests.get(f"{API_URL}/metrics", timeout=10).json()
            st.subheader("Health")
            st.json(health)
            st.subheader("Metrics")
            st.json(metrics)
        except Exception as exc:
            st.error(f"Failed to fetch status: {exc}")
