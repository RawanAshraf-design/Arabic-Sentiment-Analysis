# Arabic Sentiment Analysis

## Project Description
This project focuses on Arabic Sentiment Analysis using pretrained Transformer models and Machine Learning.

The goal is to classify Arabic reviews into three sentiment classes:
- Positive
- Neutral
- Negative

## Dataset

Dataset: HARD (Hotel Arabic Reviews Dataset)

The dataset contains 399,554 cleaned reviews divided into three sets:

- Training: 319,643 reviews
- Validation: 39,955 reviews
- Testing: 39,956 reviews

### Dataset Download Link
[Download HARD Dataset from Google Drive](https://drive.google.com/drive/folders/1-I8r60QF5HYLlteTnyR9t0s0hjYY8HS3?usp=sharing)

### Dataset Columns
- `cleaned_review`: Preprocessed Arabic review.
- `sentiment`: Sentiment label.

## Models

1. AraBERT
2. CAMeLBERT
3. MARBERTv2
4. XLM-RoBERTa
5. mBERT
6. Baseline: TF-IDF + Logistic Regression

## Project Structure

- `data/`: Dataset files and download information.
- `notebooks/`: Jupyter notebooks for data preparation, baseline, and model training.
- `models/`: Saved trained models.
- `docs/`: Documentation and results.
- `README.md`: Project documentation.
- `requirements.txt`: Project dependencies.

## Team Members

- Member 1: Dataset Preparation, EDA, Preprocessing, Baseline, AraBERT.
- Member 2: CAMeLBERT.
- Member 3: MARBERTv2.
- Member 4: XLM-RoBERTa.
- Member 5: mBERT.

## Evaluation Metrics

- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion Matrix
