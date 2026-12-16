"""Input validation and prediction for the Flask application.

Loads the saved preprocessing pipeline and classifier from
04_Save_Final_Model_Artifacts/artifacts, checks their SHA-256 hashes against
model_metadata.json, and applies them to one validated employee record.
"""
import hashlib
import json
import math
import warnings
from pathlib import Path

import joblib
import pandas as pd
import sklearn

HERE = Path(__file__).resolve().parent
ARTIFACTS = HERE / "04_Save_Final_Model_Artifacts" / "artifacts"
SCHEMA = json.loads((HERE / "input_schema.json").read_text())
METADATA = json.loads((ARTIFACTS / "model_metadata.json").read_text())

FEATURE_ORDER = SCHEMA["feature_order"]
THRESHOLD = METADATA["decision_threshold"]


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_verified(name):
    """Load an artifact only if its hash matches the one saved with the model."""
    path = ARTIFACTS / name
    if _sha256(path) != METADATA["sha256"][name]:
        raise RuntimeError(
            f"{name} does not match model_metadata.json. "
            "Re-run 04_Save_Final_Model_Artifacts/save_model_artifacts.ipynb."
        )
    return joblib.load(path)  # only load files you trust


saved_version = METADATA["library_versions"]["scikit-learn"]
if saved_version != sklearn.__version__:
    warnings.warn(
        f"Model saved with scikit-learn {saved_version} but {sklearn.__version__} is installed."
    )

PREPROCESSOR = _load_verified("preprocessing_pipeline.pkl")   # fitted on training rows only
CLASSIFIER = _load_verified("final_model.pkl")                 # Gradient Boosting, expects encoded input


def _number(data, name, low, high, whole=False):
    try:
        value = float(data[name])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"{name} is required and must be a number") from None
    if not math.isfinite(value) or not low <= value <= high:
        raise ValueError(f"{name} must be between {low} and {high}")
    if whole and not value.is_integer():
        raise ValueError(f"{name} must be a whole number")
    return value


def validate(data):
    """Return a clean dict of model inputs, or raise ValueError."""
    row = {
        "Age": _number(data, "Age", 18, 80, whole=True),
        "Monthly_Income": _number(data, "Monthly_Income", 1, 100000),
        "Distance_from_Home": _number(data, "Distance_from_Home", 0, 500),
        "Work_Environment_Satisfaction": _number(data, "Work_Environment_Satisfaction", 1, 4, whole=True),
        "Previous_Absence_Count": _number(data, "Previous_Absence_Count", 0, 100, whole=True),
    }
    row["Years_at_Company"] = _number(data, "Years_at_Company", 0, row["Age"] - 14)

    department = str(data.get("Department", "")).strip()
    if department not in SCHEMA["departments"]:
        raise ValueError(f"Unknown Department: {department!r}")
    role = str(data.get("Job_Role", "")).strip()
    if role not in SCHEMA["departments"][department]:
        raise ValueError(f"Job_Role {role!r} does not belong to Department {department!r}")
    health = str(data.get("Health_Condition", "")).strip()
    if health not in SCHEMA["health_conditions"]:
        raise ValueError(f"Health_Condition must be one of {SCHEMA['health_conditions']}")
    row.update(Department=department, Job_Role=role, Health_Condition=health)
    return row


def predict_absenteeism(data):
    """Validate one record, apply the saved preprocessing, then the saved classifier.

    Returns {'prediction': 'Yes' | 'No', 'probability': float}.
    """
    frame = pd.DataFrame([validate(data)], columns=FEATURE_ORDER)
    encoded = PREPROCESSOR.transform(frame)
    probability = float(CLASSIFIER.predict_proba(encoded)[0, 1])
    # ">" matches the classifier's own predict(), which picks the higher class.
    prediction = "Yes" if probability > THRESHOLD else "No"
    return {"prediction": prediction, "probability": round(probability, 4)}
