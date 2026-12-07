# Phishing Website Detection Using Machine Learning

*A Comparative Study of Supervised Learning Models for URL Based Phishing Classification*

**Author:** Sorav Kumar Jha
**Type:** Independent research project, June 2026
**Paper:** [phishing-detection-paper.pdf](phishing-detection-paper.pdf)

## Summary

This project compares seven supervised machine learning classifiers for detecting phishing websites from URL features: Logistic Regression, Naive Bayes, K Nearest Neighbors, Decision Tree, Random Forest, Gradient Boosting and a linear kernel SVM.

- **Dataset:** 88,647 URLs (58,000 legitimate, 30,647 phishing), 111 features (Vrbančič et al., 2020)
- **Best model:** Random Forest with 96.85% accuracy and AUC 0.995
- **5-fold cross-validation:** 96.91% ± 0.18%
- **Top features:** directory length, domain age, URL structural complexity
- **Demo:** a lightweight 18 feature model in a Flask web app that checks a URL instantly, with no WHOIS or live HTTP lookups
- **Limitation (reported honestly):** without domain-age and host based features, the demo model over flags short, clean URLs

## Tech

Python, scikit-learn, pandas, Flask. Full source code is in the appendix of the paper.

## How to cite

Jha, S. K. (2026). *Phishing Website Detection Using Machine Learning: A Comparative Study of Supervised Learning Models for URL-Based Phishing Classification*. Independent research project.
