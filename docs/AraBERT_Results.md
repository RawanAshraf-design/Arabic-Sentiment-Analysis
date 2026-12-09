# AraBERT Model – Results and Evaluation

## 1. Model Information

- Model Name: AraBERT v2
- Pretrained Model: `aubmindlab/bert-base-arabertv02`
- Task: Arabic Sentiment Classification
- Dataset: HARD Arabic Dataset
- Number of Classes: 3
- Classes: Negative, Neutral, Positive

## 2. Dataset Sampling

For this experiment, stratified sampling was used to create smaller datasets:

- Training Samples: 30,000
- Validation Samples: 5,000
- Testing Samples: 5,000

The samples were selected using `random_state=42` to support reproducibility.

## 3. Model Configuration

- Maximum Sequence Length: 128
- Number of Epochs: 1
- Training Batch Size: 8
- Evaluation Batch Size: 16
- Learning Rate: 2e-5
- Weight Decay: 0.01
- Optimizer: AdamW
- Mixed Precision Training: FP16

## 4. Test Results

| Metric | Score |
|---|---:|
| Accuracy | 88.88% |
| Macro Precision | 84.07% |
| Macro Recall | 83.28% |
| Macro F1-score | 83.63% |

## 5. Classification Report

| Class | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Negative | 82.53% | 84.05% | 83.28% |
| Neutral | 76.11% | 70.52% | 73.21% |
| Positive | 93.56% | 95.26% | 94.40% |

## 6. Confusion Matrix

| Actual / Predicted | Negative | Neutral | Positive |
|---|---:|---:|---:|
| Negative | 548 | 96 | 8 |
| Neutral | 96 | 701 | 197 |
| Positive | 20 | 139 | 3195 |

## 7. Observations

- AraBERT achieved 88.88% test accuracy.
- The model performed best on Positive reviews.
- Neutral reviews were the most challenging class.
- Some Neutral reviews were incorrectly classified as Positive.

## 8. Conclusion

AraBERT was successfully fine-tuned for three-class Arabic sentiment classification using the HARD dataset.

The model achieved a Macro F1-score of 83.63% on the test dataset. These results will be used to compare AraBERT with the other Transformer models in the project.
