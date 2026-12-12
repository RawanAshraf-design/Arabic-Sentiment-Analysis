# Member 5: mBERT Fine-Tuning and Evaluation

3-class sentiment analysis (Negative / Neutral / Positive) on the HARD Arabic hotel reviews dataset.

- Model: bert-base-multilingual-cased
- Training data: stratified sample of 12,000 reviews, 2 epochs
- MAX_LEN: 256, batch size: 16, learning rate: 2e-5

| Split | Accuracy | Macro F1 |
|---|---|---|
| Validation | 88.02% | 81.95% |
| Test | 87.98% | 82.10% |

![Confusion matrix](mbert_confusion_matrix.png)

## How to run
Open the notebook in Google Colab with a T4 GPU, put HARD_train.csv, HARD_validation.csv and HARD_test.csv in Google Drive or upload them to Colab, then run the cells in order.
