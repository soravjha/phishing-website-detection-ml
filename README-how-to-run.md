## How to run the demo

The Flask app checks a URL using an 18-feature model that needs no internet lookups.

1. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

2. Download the dataset from Vrbančič et al. (2020), "Datasets for phishing websites detection" (*Data in Brief*, 33, 106438). Use the full version with 88,647 rows and save it in this folder as `phishing_dataset.csv`. The dataset is not included in this repository.

3. Train the demo models. This creates `DecisionTree.pickle` and `RandomForest.pickle`:

   ```
   python train_demo_models.py
   ```

4. Start the app:

   ```
   python main.py
   ```

5. Open `http://localhost:5000` in your browser, enter a URL and press Check.

To reproduce the paper's results for all seven models, run `python train_models.py` instead of step 3.

### Files

| File | What it does |
| --- | --- |
| `main.py` | Flask web app |
| `features.py` | Extracts the 18 URL features |
| `templates/` | `index.html` (input page) and `result.html` (result page) |
| `train_demo_models.py` | Trains the two models used by the app |
| `train_models.py` | Trains and compares all seven classifiers |
| `phishing-detection-paper.pdf` | The research paper |

### Known limitation

The 18-feature model has no domain-age or host-based features, so it can wrongly flag short, clean URLs as phishing. The paper discusses this in Sections 5 and 6.
