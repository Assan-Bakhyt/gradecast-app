"""Loading the saved model and its test metrics (made by train.py)."""

import json
from functools import lru_cache
from pathlib import Path

import joblib

MODELS_DIR = Path(__file__).resolve().parent.parent / "models"
MODEL_FILES = {
    "no_grades": "model_no_grades.joblib",
}
METRICS_FILE = "metrics.json"


@lru_cache(maxsize=1)
def load_models():
    """Load the pipeline once and keep it in memory (no retraining)."""
    return {key: joblib.load(MODELS_DIR / name) for key, name in MODEL_FILES.items()}


@lru_cache(maxsize=1)
def load_metrics():
    """Real test metrics saved by train.py."""
    with open(MODELS_DIR / METRICS_FILE, encoding="utf-8") as f:
        return json.load(f)
