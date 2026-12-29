
import pandas as pd

human_data = pd.read_csv("dataset/human_features.csv")
ai_data = pd.read_csv("dataset/ai_features.csv")

human_data["label"] = 0
ai_data["label"] = 1

combined_data = pd.concat(
    [human_data, ai_data],
    ignore_index=True
)

combined_data.to_csv("dataset/features.csv", index=False)

print("Dataset combined successfully!")
print("Total samples:", len(combined_data))
print("\nLabel distribution:")
print(combined_data["label"].value_counts())
