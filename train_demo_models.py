import pandas as pd, pickle
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

FEATURE_COLS = [
    "qty_dot_url", "qty_hyphen_url", "qty_underline_url", "qty_slash_url",
    "qty_questionmark_url", "qty_equal_url", "qty_at_url", "length_url",
    "qty_dot_domain", "qty_hyphen_domain", "domain_length", "domain_in_ip",
    "qty_slash_directory", "directory_length", "tld_present_params",
    "qty_params", "email_in_url", "url_shortened",
]

df = pd.read_csv("phishing_dataset.csv")
X = df[FEATURE_COLS]; y = df["phishing"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

dt = DecisionTreeClassifier(max_depth=12, random_state=42)
dt.fit(X_train, y_train)
print("Decision Tree accuracy:", accuracy_score(y_test, dt.predict(X_test)))

rf = RandomForestClassifier(n_estimators=150, max_depth=15,
    random_state=42, n_jobs=-1)
rf.fit(X_train, y_train)
print("Random Forest accuracy:", accuracy_score(y_test, rf.predict(X_test)))

pickle.dump(dt, open("DecisionTree.pickle", "wb"))
pickle.dump(rf, open("RandomForest.pickle", "wb"))
