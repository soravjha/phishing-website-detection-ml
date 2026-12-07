# Notes

How to run the code from the paper *Phishing Website Detection Using Machine Learning* (Sorav Kumar Jha, June 2026).

## Files

| File | What it does |
|---|---|
| `features.py` | Computes the 18 URL-only features from a URL string (no network calls) |
| `train_models.py` | Trains and compares the seven classifiers on the full 111-feature dataset |
| `train_demo_models.py` | Trains the lightweight Decision Tree and Random Forest on the 18 features and saves them as `DecisionTree.pickle` and `RandomForest.pickle` |
| `main.py` | Flask web app that loads those models and predicts from a URL |
| `requirements.txt` | Python packages needed |

## Setup

```
pip install -r requirements.txt
```

You also need the public dataset **Phishing Websites Dataset** (Vrbančič, Fister Jr. and Podgorelec, 2020, *Data in Brief* 33, 106438). Save it as `phishing_dataset.csv` in this folder. The label column must be named `phishing`.

## Run

1. Full comparison: `python train_models.py`
2. Train the demo models: `python train_demo_models.py`
3. Start the web app: `python main.py`, then open http://localhost:5000

## Known gaps

- The Flask app needs `templates/index.html` and `templates/result.html`. These are not included in the paper's appendix, so they are not in this repository yet.
- `train_models.py` is the version printed in the paper's appendix. It prints the per-model metrics, but the cross-validation, ROC, confusion matrix and feature-importance steps used for the figures in Section 4 are not part of that listing.
- Do not load `.pickle` files from sources you do not trust.

## Known limitation of the demo model

With domain-age and host-based features removed, the 18-feature model often flags short, clean URLs as phishing. This is documented in Sections 4 and 5 of the paper.
