
import json
import pandas as pd
from analyzer import analyze_code

input_file = "dataset/raw/human/samples.jsonl"

features = []

print("Extracting features...")

with open(input_file, "r", encoding="utf-8") as file:

    for line in file:

        sample = json.loads(line)
        code = sample.get("code", "")

        try:
            result = analyze_code(code)
            features.append(result)

        except (SyntaxError, ValueError, TypeError):
            continue

df = pd.DataFrame(features)

df.to_csv(
    "dataset/human_features.csv",
    index=False
)

print("Feature extraction completed!")
print("Total valid samples:", len(df))
print(df.head())
