# mBERT Model

This folder contains the fine-tuned Multilingual BERT (mBERT) model for Arabic Sentiment Analysis.

## Model Information

- Model: bert-base-multilingual-cased (mBERT)
- Architecture: BERT
- Dataset: HARD Arabic Dataset
- Task: Three-class Arabic Sentiment Classification (Negative / Neutral / Positive)

## Training Setup

- Training sample: 12,000 reviews (stratified) from the shared training split
- Epochs: 2
- Learning rate: 2e-5
- Batch size: 16
- Max sequence length: 256
- Random seed: 42

## Model Files

The trained model weights, configuration, and tokenizer are hosted on Hugging Face.

## Hugging Face Repository

[Download mBERT Model](https://huggingface.co/hana123467/arabic-sentiment-mbert-hard)

## Test Performance

- Accuracy: 87.98%
- Macro Precision: 83.34%
- Macro Recall: 80.99%
- Macro F1-score: 82.10%
- Weighted Precision: 87.65%
- Weighted Recall: 87.98%
- Weighted F1-score: 87.77%

Per-class F1 on the test set: Negative 80.22%, Neutral 72.24%, Positive 93.84%.

## How to Use

```python
from transformers import pipeline

clf = pipeline("text-classification", model="hana123467/arabic-sentiment-mbert-hard")
print(clf("الفندق نظيف والموظفين محترمين جدا"))
```
