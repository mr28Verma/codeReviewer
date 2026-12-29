
import json

input_file = "dataset/raw/ai/samples.jsonl"
output_file = "dataset/raw/ai/clean_samples.jsonl"

unique_codes = set()
clean_samples = []

with open(input_file, "r", encoding="utf-8") as file:

    for line in file:
        sample = json.loads(line)

        code = sample.get("code", "").strip()

        if code and code not in unique_codes:
            unique_codes.add(code)
            clean_samples.append(sample)

with open(output_file, "w", encoding="utf-8") as file:

    for sample in clean_samples:
        file.write(json.dumps(sample) + "\n")

print("Cleaning completed!")
print("Original samples:", 110)
print("Unique samples:", len(clean_samples))
print("Removed duplicates:", 110 - len(clean_samples))
