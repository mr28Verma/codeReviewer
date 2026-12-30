import pandas as pd

data = pd.read_csv("dataset/features.csv")

print("DATASET SHAPE:", data.shape)

print("\nDATA:")
print(data.to_string())

print("\nLABEL DISTRIBUTION:")
print(data["label"].value_counts().to_dict())

print("\nMISSING VALUES:")
print(data.isnull().sum().to_dict())

print("\nDUPLICATES:")
print(data.duplicated().sum())