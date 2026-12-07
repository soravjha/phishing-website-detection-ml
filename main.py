from flask import Flask, request, render_template
import pickle
import pandas as pd
from features import extract_features

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home_page():
    return render_template("index.html")

@app.route('/predict', methods=['POST', 'GET'])
def predict():
    if request.method == 'POST':
        try:
            web_link = str(request.form['link'])
            model_choice = int(request.form['model'])
            feat_dict = extract_features(web_link)
            data = pd.DataFrame([feat_dict])
            filename = 'DecisionTree.pickle' if model_choice == 1 else 'RandomForest.pickle'
            loaded_model = pickle.load(open(filename, 'rb'))
            prediction = loaded_model.predict(data)[0]
            proba = loaded_model.predict_proba(data)[0]
            confidence = round(max(proba) * 100, 1)
            is_phishing = bool(prediction == 1)
            return render_template('result.html', pred=is_phishing,
                link=web_link, confidence=confidence, features=feat_dict)
        except Exception as e:
            return f"Something went wrong: {e}"
    else:
        return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=False, port=5000)
