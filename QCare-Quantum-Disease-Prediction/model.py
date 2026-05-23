# model.py — scikit-learn training, serialization, and inference

import os
import sys
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, roc_auc_score


# ---------------------------------------------------------------------------
# Dataset generation
# ---------------------------------------------------------------------------

def generate_dataset(output_path: str, n_rows: int = 1200) -> None:
    """
    Generate synthetic patient data and save to a CSV file.

    Each row contains 10 pre-normalized features (all in [0, 1]) and a binary
    risk_label derived from a weighted sum of risk factors plus Gaussian noise.

    Args:
        output_path: Destination path for the CSV file.
        n_rows:      Number of synthetic rows to generate (default 1200).
    """
    rng = np.random.default_rng(seed=42)

    # Continuous features — uniform in [0, 1]
    age               = rng.uniform(0.0, 1.0, n_rows)
    sleep_hours       = rng.uniform(0.0, 1.0, n_rows)
    stress_level      = rng.uniform(0.0, 1.0, n_rows)
    bmi               = rng.uniform(0.0, 1.0, n_rows)

    # Binary features — Bernoulli
    chest_pain            = rng.integers(0, 2, n_rows).astype(float)
    difficulty_breathing  = rng.integers(0, 2, n_rows).astype(float)
    fever_cough           = rng.integers(0, 2, n_rows).astype(float)
    smoking               = rng.integers(0, 2, n_rows).astype(float)
    alcohol               = rng.integers(0, 2, n_rows).astype(float)

    # Ordinal feature — physical_activity: 0, 0.5, or 1.0
    physical_activity = rng.choice([0.0, 0.5, 1.0], n_rows)

    # Weighted risk score
    score = (
        0.20 * chest_pain
        + 0.15 * difficulty_breathing
        + 0.15 * fever_cough
        + 0.10 * smoking
        + 0.10 * (1.0 - sleep_hours)
        + 0.10 * stress_level
        + 0.10 * bmi
        + 0.10 * (1.0 - physical_activity)
    )

    # Add Gaussian noise to make the dataset non-trivially separable
    noise = rng.normal(0.0, 0.05, n_rows)
    risk_label = (score + noise > 0.45).astype(int)

    df = pd.DataFrame({
        "age":                  age,
        "chest_pain":           chest_pain.astype(int),
        "difficulty_breathing": difficulty_breathing.astype(int),
        "fever_cough":          fever_cough.astype(int),
        "sleep_hours":          sleep_hours,
        "stress_level":         stress_level,
        "physical_activity":    physical_activity,
        "bmi":                  bmi,
        "smoking":              smoking.astype(int),
        "alcohol":              alcohol.astype(int),
        "risk_label":           risk_label,
    })

    # Ensure the output directory exists
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

    df.to_csv(output_path, index=False)
    print(f"Dataset saved to '{output_path}' ({n_rows} rows).")


# ---------------------------------------------------------------------------
# Classical ML — training and serialization
# ---------------------------------------------------------------------------

FEATURE_COLUMNS = [
    "age", "chest_pain", "difficulty_breathing", "fever_cough",
    "sleep_hours", "stress_level", "physical_activity", "bmi",
    "smoking", "alcohol",
]
TARGET_COLUMN = "risk_label"


def train_and_save(dataset_path: str, model_path: str) -> None:
    """
    Load the CSV dataset, train a RandomForestClassifier, and serialize it.

    Args:
        dataset_path: Path to the training CSV file.
        model_path:   Destination path for the serialized model (.pkl).

    Raises:
        FileNotFoundError: If the CSV file is not found at dataset_path.
    """
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(
            f"Dataset not found at '{dataset_path}'. "
            "Run: python model.py generate"
        )

    df = pd.read_csv(dataset_path)
    X = df[FEATURE_COLUMNS].values
    y = df[TARGET_COLUMN].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    y_pred  = clf.predict(X_test)
    y_proba = clf.predict_proba(X_test)[:, 1]
    acc = accuracy_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_proba)
    print(f"Test accuracy: {acc:.4f}  |  AUC: {auc:.4f}")

    os.makedirs(os.path.dirname(model_path) if os.path.dirname(model_path) else ".", exist_ok=True)
    joblib.dump(clf, model_path)
    print(f"Model saved to '{model_path}'.")


# ---------------------------------------------------------------------------
# Inference helpers
# ---------------------------------------------------------------------------

def load_model(model_path: str) -> RandomForestClassifier:
    """
    Load and return the serialized RandomForestClassifier.

    Args:
        model_path: Path to the .pkl file.

    Raises:
        FileNotFoundError: If the file does not exist at model_path.
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(
            f"Trained model not found at '{model_path}'. "
            "Run: python model.py train"
        )
    return joblib.load(model_path)


def predict_proba(model: RandomForestClassifier, feature_vector: list) -> float:
    """
    Return P(High Risk) in [0.0, 1.0] for the given feature vector.

    Args:
        model:          A trained RandomForestClassifier.
        feature_vector: A list/array of 10 normalized floats.

    Returns:
        Probability of High Risk as a float in [0.0, 1.0].
    """
    return float(model.predict_proba([feature_vector])[0][1])


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""

    if command == "generate":
        generate_dataset("dataset/disease_data.csv")
    elif command == "train":
        train_and_save("dataset/disease_data.csv", "models/trained_model.pkl")
    else:
        print("Usage:")
        print("  python model.py generate   # generate dataset/disease_data.csv")
        print("  python model.py train      # train and save models/trained_model.pkl")
        sys.exit(1)
