# SCRUM-24: Save Final Model and Preprocessing Objects

Final model: **Gradient Boosting** (selected in SCRUM-20). All files are in `artifacts/`.

| File | Contents | Use |
|---|---|---|
| `absenteeism_pipeline.pkl` | Fitted preprocessing + classifier | **Use this in Flask.** Takes raw feature values, returns 0 (No) or 1 (Yes) |
| `preprocessing_pipeline.pkl` | Fitted preprocessing only | Inspection, or for testing parts separately |
| `final_model.pkl` | Classifier only | Needs the 72 encoded features. Not for direct use with raw input |
| `feature_names.json` | 9 input features in order, categories, 72 encoded names | Form and validation reference |
| `model_metadata.json` | Parameters, metrics, library versions, SHA-256 hashes, limitations | Documentation and version checks |

## Run
```
pip install -r ../requirements.txt
jupyter nbconvert --to notebook --execute --inplace save_model_artifacts.ipynb
```
Run the SCRUM-15 and SCRUM-20 notebooks first.

## Load in Flask
```python
from load_artifacts import load_artifacts   # add this folder to sys.path
pipeline, metadata = load_artifacts()
```
Then pass a one-row DataFrame with the 9 feature names. Input order does not matter, but names must match. Validate input first with `../03_Model_Evaluation_and_Selection/predictor.py`, because unknown categories are silently ignored by the model.

## Verified in the notebook
- Reloaded pipeline predictions and probabilities equal the original.
- Preprocessing + classifier used separately equal the full pipeline.
- Preprocessing equals the SCRUM-15 object.
- Test F1 0.8521 and recall 0.8633 equal the SCRUM-20 results.
- Loads in a fresh Python process; both classes (Yes/No) can be predicted.
- Missing column raises an error; hashes in metadata match the files.

## Cautions
- Use scikit-learn 1.9.1, the version that saved the files. `load_artifacts` warns on a mismatch.
- Load pickle files only from a source you trust.
- The model depends mainly on Age; see the SCRUM-20 report.
