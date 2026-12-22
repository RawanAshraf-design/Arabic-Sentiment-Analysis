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
## Results (test set)

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 | Test reviews |
|---|---|---|---|---|---|
| XLM-RoBERTa | 89.91 | 85.79 | 84.02 | **84.87** | 39,956 |
| MARBERTv2 | 89.14 | 84.91 | 83.27 | 84.05 | 5,000 |
| CAMeLBERT | 89.33 | 84.35 | 83.60 | 83.86 | 39,955 |
| AraBERT | 88.88 | 84.07 | 83.28 | 83.63 | 5,000 |
| mBERT | 87.98 | 83.34 | 80.99 | 82.10 | 39,956 |
| TF-IDF + Logistic Regression | 87.64 | 84.10 | 79.30 | 81.38 | 39,956 |

AraBERT and MARBERTv2 were evaluated on a 5,000-review sample, so their scores are not strictly comparable.

## Bonus features

### How to run
```bash
pip install -r requirements-bonus.txt
python api/download_camelbert.py
uvicorn api.app:app --port 8000
streamlit run frontend/streamlit_app.py   # second terminal
```

### FastAPI (http://127.0.0.1:8000/docs)
![Swagger](docs/swagger.png)

### Real-time client (http://127.0.0.1:8000/live)
![Live](docs/live.png)

### Streamlit front end
![Streamlit](docs/streamlit.png)

### Quantization (XLM-RoBERTa, 2,000 test reviews, CPU)
| | Size (MB) | Latency (ms) | Accuracy | Macro F1 |
|---|---|---|---|---|
| Original FP32 | 1112 | 159.7 | 90.0% | 85.27% |
| Dynamic INT8 | 856 | 65.6 | 90.4% | 86.08% |                                                                                                                      ## Performance graphs
![Macro F1](docs/f1_comparison.png)
![Confusion matrices](docs/confusion_matrices.png)
![Quantization](docs/quantization.png)

## Explainability (LIME, XLM-RoBERTa)
![Top words per class](docs/lime_global_words.png)

## Running the notebooks
Upload the HARD CSV files to Google Colab or Google Drive (see the dataset link above), then run the notebooks in `notebooks/` cell by cell, starting with `01_Shared_Data_Preparation_Baseline.ipynb`. Model training needs a GPU runtime.
