
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"

HUMAN_FILE = DATASET_DIR / "human_features.csv"
AI_FILE = DATASET_DIR / "ai_features.csv"
OUTPUT_FILE = DATASET_DIR / "features.csv"


def combine_datasets():

    human_data = pd.read_csv(HUMAN_FILE)
    ai_data = pd.read_csv(AI_FILE)

    if list(human_data.columns) != list(ai_data.columns):
        raise ValueError("Human and AI feature columns do not match.")

    human_data["label"] = 0
    ai_data["label"] = 1

    combined_data = pd.concat(
        [human_data, ai_data],
        ignore_index=True
    )

    combined_data = combined_data.sample(
        frac=1,
        random_state=42
    ).reset_index(drop=True)

    combined_data.to_csv(OUTPUT_FILE, index=False)

    print("Dataset combined successfully!")
    print("Total samples:", len(combined_data))

    print("\nLabel distribution:")
    print(combined_data["label"].value_counts())

    print("\nFeatures:", len(combined_data.columns) - 1)
    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    combine_datasets()
