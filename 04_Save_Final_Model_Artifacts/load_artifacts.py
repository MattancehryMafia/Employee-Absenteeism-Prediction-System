"""Load the saved SCRUM-24 artifacts safely (Flask developers: use this)."""
import json
import warnings
from pathlib import Path

import joblib
import sklearn

HERE = Path(__file__).resolve().parent / "artifacts"


def load_artifacts():
    """Return (full_pipeline, metadata). Only load pickle files you trust."""
    metadata = json.loads((HERE / "model_metadata.json").read_text())
    if metadata["library_versions"]["scikit-learn"] != sklearn.__version__:
        warnings.warn(
            f"Model saved with scikit-learn {metadata['library_versions']['scikit-learn']} "
            f"but {sklearn.__version__} is installed. Install the saved version.")
    pipeline = joblib.load(HERE / "absenteeism_pipeline.pkl")
    return pipeline, metadata
