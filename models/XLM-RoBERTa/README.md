# XLM-RoBERTa Fine-Tuned Model

## Overview
This folder contains the fine-tuned XLM-RoBERTa model for Arabic Sentiment Classification.

## Base Model
xlm-roberta-base

## Task
Arabic Hotel Reviews Sentiment Classification.

## Sentiment Classes
- Negative
- Neutral
- Positive

## Training Configuration
- Number of Epochs: 1
- Learning Rate: 2e-5
- Batch Size: 16 (8 with gradient accumulation of 2)
- Maximum Sequence Length: 128
- Seed: 42
- Mixed precision (fp16)

## Test Evaluation Results

| Metric | Score |
|---|---|
| Accuracy | 89.91% |
| Macro Precision | 85.79% |
| Macro Recall | 84.02% |
| Macro F1-score | 84.87% |

## Classification Report

| Class | Precision | Recall | F1-score |
|---|---|---|---|
| Negative | 0.85 | 0.82 | 0.84 |
| Neutral | 0.78 | 0.74 | 0.76 |
| Positive | 0.94 | 0.96 | 0.95 |

## Model Download
[Download XLM-RoBERTa Fine-Tuned Model](https://huggingface.co/mennaAbdelrahman/xlm-roberta-arabic-sentiment)

## Files
The download contains:
- Fine-tuned XLM-RoBERTa model
- Tokenizer files
- Model configuration
