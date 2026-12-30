
from pathlib import Path
import json
import pandas as pd

from analyzer import analyze_code


BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "raw" / "ai" / "samples.jsonl"
OUTPUT_FILE = BASE_DIR / "dataset" / "ai_features.csv"


def extract_features():

    print("Input file:", INPUT_FILE)

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    features = []
    skipped = 0

    print("Extracting AI code features...")

    with open(INPUT_FILE, "r", encoding="utf-8") as file:

        for line in file:

            if not line.strip():
                continue

            try:
                sample = json.loads(line)
                code = sample.get("code", "")

                if not isinstance(code, str) or not code.strip():
                    skipped += 1
                    continue

                features.append(analyze_code(code))

            except (SyntaxError, ValueError, TypeError, KeyError):
                skipped += 1

    if not features:
        raise ValueError("No valid AI code samples found.")

    df = pd.DataFrame(features)
    df.to_csv(OUTPUT_FILE, index=False)

    print("\nAI feature extraction completed!")
    print("Valid samples:", len(df))
    print("Skipped samples:", skipped)
    print("Features:", len(df.columns))
    print("Saved:", OUTPUT_FILE)


if __name__ == "__main__":
    extract_features()
