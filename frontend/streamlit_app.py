"""Run (with the API running):  streamlit run frontend/streamlit_app.py"""
import requests
import streamlit as st

API = "http://127.0.0.1:8000"
st.title("Arabic Sentiment Analysis")
try:
    models = requests.get(f"{API}/health", timeout=5).json()["loaded"]
except requests.RequestException:
    st.error("Start the API first: uvicorn api.app:app")
    st.stop()
if not models:
    st.error("No model is loaded, see /health")
    st.stop()

model = st.selectbox("Model", models)
text = st.text_area("اكتب التقييم")
if st.button("Analyze"):
    r = requests.post(f"{API}/predict", json={"text": text, "model": model}, timeout=60)
    if r.ok:
        d = r.json()
        st.metric(d["label"], f"{d['confidence']:.1%}")
        st.bar_chart(d["scores"])
    else:
        st.error(r.json()["detail"])
