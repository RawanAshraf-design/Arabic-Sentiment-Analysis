"""FastAPI backend for Arabic sentiment analysis.
Run from the repo root:  uvicorn api.app:app --port 8000
"""
import os, re, time
from contextlib import asynccontextmanager
from pathlib import Path

import torch
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from transformers import AutoModelForSequenceClassification, AutoTokenizer

ROOT = Path(__file__).resolve().parents[1]
MODELS_DIR = Path(os.getenv("MODELS_DIR", ROOT / "models"))
LABELS = ["Negative", "Neutral", "Positive"]  # same label2id in the notebooks

# name: (Hugging Face repo or None, max_length used in training)
REGISTRY = {
    "xlm-roberta": ("mennaAbdelrahman/xlm-roberta-arabic-sentiment", 128),
    "camelbert": (None, 128),  # local only: python api/download_camelbert.py
    "marbert": ("zeinawalid80/MARBERTv2-Arabic-Sentiment", 128),
    "arabert": ("rawanash23/Arabic-Sentiment-Analysis-AraBERT", 128),
    "mbert": ("hana123467/arabic-sentiment-mbert-hard", 256),
}
DEFAULT_MODEL = "xlm-roberta"  # best macro F1
loaded, errors = {}, {}


def clean_arabic_text(text: str) -> str:
    """Exactly the same cleaning as the data preparation notebook."""
    text = re.sub(r"[\u064B-\u065F\u0670]", "", text)
    text = re.sub(r"ـ", "", text)
    text = re.sub(r"[أإآ]", "ا", text)
    text = re.sub(r"ى", "ي", text)
    text = re.sub(r"http\S+|www\.\S+", "", text)
    return re.sub(r"\s+", " ", text).strip()


def load_models():
    wanted = os.getenv("MODELS", ",".join(REGISTRY)).split(",")
    for name in wanted:
        repo, max_len = REGISTRY[name]
        local = MODELS_DIR / name
        source = str(local) if (local / "config.json").exists() else repo
        if source is None:
            errors[name] = f"Put the model files in {local}"
            continue
        try:
            tok = AutoTokenizer.from_pretrained(source)
            model = AutoModelForSequenceClassification.from_pretrained(source).eval()
            loaded[name] = (tok, model, max_len)
        except Exception as e:  # one broken model must not stop the others
            errors[name] = str(e)
            print(f"Could not load {name}: {e}")


@asynccontextmanager
async def lifespan(_):
    load_models()  # once, at startup
    yield


app = FastAPI(title="Arabic Sentiment API", lifespan=lifespan)


class Request(BaseModel):
    text: str = Field(..., max_length=5000, examples=["الفندق نظيف والموظفين محترمين جدا"])
    model: str = Field(DEFAULT_MODEL, examples=[DEFAULT_MODEL])


@app.get("/health")
def health():
    return {"status": "ok" if loaded else "no_models", "loaded": list(loaded), "failed": errors}


@app.post("/predict")
def predict(req: Request):
    if req.model not in REGISTRY:
        raise HTTPException(400, f"Unknown model. Choose from: {list(REGISTRY)}")
    if req.model not in loaded:
        raise HTTPException(503, f"Model '{req.model}' is not loaded, see /health")
    text = clean_arabic_text(req.text)
    if not re.search(r"[\u0621-\u064A]", text):
        raise HTTPException(422, "Text must contain Arabic letters")
    tok, model, max_len = loaded[req.model]
    start = time.perf_counter()
    enc = tok(text, truncation=True, max_length=max_len, return_tensors="pt")
    with torch.inference_mode():
        probs = model(**enc).logits.softmax(-1)[0].tolist()
    best = max(range(3), key=probs.__getitem__)
    return {
        "model": req.model,
        "label": LABELS[best],
        "confidence": round(probs[best], 4),
        "scores": {l: round(p, 4) for l, p in zip(LABELS, probs)},
        "latency_ms": round((time.perf_counter() - start) * 1000, 1),
    }


@app.get("/live", include_in_schema=False)
def live():
    return FileResponse(ROOT / "realtime" / "live.html")
