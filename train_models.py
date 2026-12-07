import pandas as pd, numpy as np, json, time
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, precision_score, recall_score, \
    f1_score, roc_auc_score, confusion_matrix, roc_curve

np.random.seed(42)
df = pd.read_csv("phishing_dataset.csv")
X = df.drop(columns=["phishing"]); y = df["phishing"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

models = {
    "Logistic Regression": (LogisticRegression(max_iter=1000, random_state=42), True),
    "Naive Bayes": (GaussianNB(), True),
    "K-Nearest Neighbors": (KNeighborsClassifier(n_neighbors=5), True),
    "Decision Tree": (DecisionTreeClassifier(max_depth=15, random_state=42), False),
    "Random Forest": (RandomForestClassifier(n_estimators=200, max_depth=20,
        random_state=42, n_jobs=-1), False),
    "Gradient Boosting": (GradientBoostingClassifier(n_estimators=150,
        max_depth=4, random_state=42), False),
    "SVM (linear)": (SVC(kernel="linear", probability=True, random_state=42), True),
}

results = {}
for name, (model, needs_scaling) in models.items():
    Xtr, Xte = (X_train_scaled, X_test_scaled) if needs_scaling else (X_train, X_test)
    model.fit(Xtr, y_train)
    y_pred = model.predict(Xte)
    y_proba = model.predict_proba(Xte)[:, 1]
    results[name] = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1": f1_score(y_test, y_pred),
        "auc": roc_auc_score(y_test, y_proba),
    }
    print(name, results[name])
