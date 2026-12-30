
from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_FILE = BASE_DIR / "dataset" / "features.csv"
MODEL_DIR = BASE_DIR / "backend" / "models"
MODEL_FILE = MODEL_DIR / "code_detector.pkl"


def train_model():

    if not DATASET_FILE.exists():
        raise FileNotFoundError("Combined dataset not found.")

    print("Loading dataset...")

    data = pd.read_csv(DATASET_FILE)

    X = data.drop(columns=["label"])
    y = data["label"]

    print("Total samples:", len(data))
    print("Total features:", len(X.columns))

    print("\nSplitting dataset...")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Training samples:", len(X_train))
    print("Testing samples:", len(X_test))

    print("\nTraining Random Forest model...")

    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=None,
        min_samples_split=4,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    print("\nEvaluating model...")

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nAccuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            target_names=["Human-written", "AI-generated"],
            zero_division=0
        )
    )

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\nFeature Importance:")

    importance = pd.DataFrame({
        "feature": X.columns,
        "importance": model.feature_importances_
    })

    importance = importance.sort_values(
        by="importance",
        ascending=False
    )

    print(importance.to_string(index=False))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, MODEL_FILE)

    print("\nModel trained and saved successfully!")
    print("Model location:", MODEL_FILE)


if __name__ == "__main__":
    train_model()
