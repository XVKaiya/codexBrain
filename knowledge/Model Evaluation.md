---
tags:
  - group/data
  - ai
  - ml
category: data-ai
topics:
  - metrics
  - validation
  - experiments
---

# Model Evaluation

## Purpose

Model evaluation checks whether a model is useful, robust, and safe enough for its intended context.

## Metrics

- Classification: precision, recall, F1, ROC AUC.
- Regression: MAE, RMSE, R-squared.
- Ranking: NDCG, MAP, MRR.
- Generation: task-specific human or automated evaluation.

## Risks

- Data leakage.
- Overfitting to a benchmark.
- Ignoring calibration.
- Optimizing a proxy metric that misses user impact.
