from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_FILE = BASE_DIR / "dataset" / "code_dataset.csv"


def load_dataset():
    return pd.read_csv(DATASET_FILE)


data = load_dataset()