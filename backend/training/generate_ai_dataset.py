import json
import os

import requests


URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"

TASKS = [
    "Create a Python calculator using functions.",
    "Implement a stack using a Python class.",
    "Implement a queue using a Python class.",
    "Create a student management system.",
    "Implement insertion sort.",
    "Implement bubble sort.",
    "Implement selection sort.",
    "Create a library management system.",
    "Implement linear search.",
    "Create a simple contact management program.",
    "Implement a linked list.",
    "Create a file handling program.",
    "Implement a recursive function to calculate power.",
    "Create a program to validate email addresses.",
    "Implement a dictionary-based inventory system.",
    "Create a password strength checker.",
    "Implement a function to find the second largest number.",
    "Create a temperature converter.",
    "Implement a simple banking system.",
    "Create a program to find common elements in two lists."
]

OUTPUT_FILE = "dataset/raw/ai/samples.jsonl"
BATCH_SIZE = 100


def generate_dataset():
    os.makedirs("dataset/raw/ai", exist_ok=True)

    print("Generating AI code...")

    with open(OUTPUT_FILE, "a", encoding="utf-8") as file:
        for i in range(BATCH_SIZE):
            task = TASKS[i % len(TASKS)]

            prompt = (
                f"{task} Variation number {i + 1}. "
                "Return only valid Python code without Markdown "
                "fences or explanations."
            )

            try:
                response = requests.post(
                    URL,
                    json={
                        "model": MODEL,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()

                code = response.json()["response"].strip()
                code = code.replace("```python", "")
                code = code.replace("```", "").strip()

                if not code:
                    continue

                record = {
                    "code": code,
                    "prompt": prompt,
                    "model": MODEL
                }

                file.write(json.dumps(record) + "\n")
                file.flush()

                print(f"Generated sample {i + 1}/{BATCH_SIZE}")

            except requests.RequestException as error:
                print("Generation failed:", error)

    print("Batch generation completed!")


if __name__ == "__main__":
    generate_dataset()