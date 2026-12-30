from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_FILE = BASE_DIR / "dataset" / "features.csv"


def inspect_dataset():
    data = pd.read_csv(DATASET_FILE)

    print("DATASET SHAPE:", data.shape)

    print("\nDATA:")
    print(data.to_string())

    print("\nLABEL DISTRIBUTION:")
    print(data["label"].value_counts().to_dict())

    print("\nMISSING VALUES:")
    print(data.isnull().sum().to_dict())

    print("\nDUPLICATES:")
    print(data.duplicated().sum())


if __name__ == "__main__":
    inspect_dataset()