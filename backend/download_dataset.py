
from datasets import load_dataset
from itertools import islice
import json
import os

print("Connecting to Hugging Face...", flush=True)

dataset = load_dataset(
    "khemprogrammer/code-search-net-python",
    split="train",
    streaming=True
)

print("Connection successful!", flush=True)

os.makedirs("dataset/raw/human", exist_ok=True)

with open(
    "dataset/raw/human/samples.jsonl",
    "w",
    encoding="utf-8"
) as file:

    for sample in islice(dataset, 1000):
        file.write(json.dumps({
            "code": sample["code"],
            "repo": sample["repo"],
            "url": sample["url"]
        }) + "\n")

print("1000 samples saved successfully!")