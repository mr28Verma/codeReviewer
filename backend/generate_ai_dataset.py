
import requests
import json
import os

url = "http://localhost:11434/api/generate"
model = "llama3.2:3b"

tasks = [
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

output_file = "dataset/raw/ai/samples.jsonl"
batch_size = 100

os.makedirs("dataset/raw/ai", exist_ok=True)

print("Generating AI code...")

with open(output_file, "a", encoding="utf-8") as file:

    for i in range(batch_size):

        task = tasks[i % len(tasks)]

        prompt = (
            task
            + f" Variation number {i + 1}. "
            + "Return only valid Python code without Markdown fences or explanations."
        )

        try:
            response = requests.post(
                url,
                json={
                    "model": model,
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
                "model": model
            }

            file.write(json.dumps(record) + "\n")
            file.flush()

            print(f"Generated sample {i + 1}/{batch_size}")

        except requests.RequestException as error:
            print("Generation failed:", error)

print("Batch generation completed!")
