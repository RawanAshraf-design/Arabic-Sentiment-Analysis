# CAMeLBERT Fine-Tuned Model

## 1. Overview
This notebook implements a fine-tuned CAMeLBERT model for Arabic sentiment classification using the HARD Hotel Reviews dataset.

The model classifies Arabic hotel reviews into three sentiment categories:
- Negative
- Neutral
- Positive

## 2. Base Model
- **Pre-trained Model:** `CAMeL-Lab/bert-base-arabic-camelbert-mix`
- **Task:** Arabic Sentiment Classification
- **Text Column:** `cleaned_review`
- **Label Column:** `sentiment`

## 3. Training Configuration
The model was fine-tuned using the following configuration:

| Parameter | Value |
|---|---|
| Epochs | 3 |
| Learning Rate | 2e-5 |
| Training Batch Size | 16 |
| Evaluation Batch Size | 16 |
| Weight Decay | 0.01 |
| Maximum Sequence Length | 128 |
| Best Model Selection Metric | F1-score |

## 4. Dataset Information

The notebook loaded the following prepared datasets:

| Dataset | Number of Samples |
|---|---:|
| Training | 37,064 |
| Validation | 35,232 |
| Testing | 39,956 |

The final test evaluation included 39,955 samples after tokenization.

## 5. Test Evaluation Results

The following results were obtained from the notebook's test evaluation:

| Metric | Score |
|---|---:|
| Accuracy | 89.33% |
| Precision | 89.09% |
| Recall | 89.33% |
| F1-score | 89.14% |

## 6. Classification Report

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Negative | 0.80 | 0.85 | 0.83 |
| Neutral | 0.79 | 0.70 | 0.74 |
| Positive | 0.94 | 0.96 | 0.95 |
| **Macro Average** | **0.84** | **0.84** | **0.84** |
| **Weighted Average** | **0.89** | **0.89** | **0.89** |

## 7. Model Evaluation

The model achieved an overall test accuracy of 89.33%.

The classification report shows that the model performs best on Positive reviews, while Neutral reviews are more challenging to classify.

A confusion matrix was also generated in the notebook to visualize the model's classification performance across the three sentiment classes.

## 8. Model Download

The fine-tuned CAMeLBERT model can be downloaded from Google Drive:

[Download CAMeLBERT Model](https://drive.google.com/file/d/1T98U6ftBim253CUOT994nYC3bJTfi-I4/view?usp=sharing)

The downloaded ZIP file contains:
- Fine-tuned CAMeLBERT model
- Tokenizer files
- Model configuration

## 9. Notebook

The complete implementation, training process, and evaluation results are available in:

`notebooks/CAMeLBERT1.ipynb`
