"""Input validation and prediction helper for the Flask application."""
import json
import math
from pathlib import Path

import joblib
import pandas as pd

HERE = Path(__file__).resolve().parent
SCHEMA = json.loads((HERE / "input_schema.json").read_text())
MODEL = joblib.load(HERE / "04_Save_Final_Model_Artifacts" / "artifacts" / "absenteeism_pipeline.pkl")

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
    """data: dict keyed by feature name. Returns {'prediction': 'Yes'|'No', 'probability': float}."""
    frame = pd.DataFrame([validate(data)], columns=SCHEMA["feature_order"])
    probability = float(MODEL.predict_proba(frame)[0, 1])
    label = "Yes" if MODEL.predict(frame)[0] == 1 else "No"
    return {"prediction": label, "probability": round(probability, 4)}
