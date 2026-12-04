# Project Documentation

This folder contains the documentation for the Arabic Sentiment Analysis project.

## Project Overview
The project aims to classify Arabic hotel reviews into three sentiment categories:
- Positive
- Neutral
- Negative

## Dataset Preparation
The HARD dataset was cleaned and preprocessed before model training.

The dataset was divided into:
- Training set: 80%
- Validation set: 10%
- Testing set: 10%

The split was stratified to preserve the sentiment distribution.

## Baseline Model
TF-IDF was used for text feature extraction, followed by Logistic Regression for sentiment classification.

## Transformer Models
The project compares five pretrained Transformer models:
1. AraBERT
2. CAMeLBERT
3. MARBERTv2
4. XLM-RoBERTa
5. mBERT

## Evaluation
Models will be evaluated using:
- Accuracy
- Precision
- Recall
- Macro F1-score
- Confusion Matrix

Final comparison results will be added after all models have been evaluated.
