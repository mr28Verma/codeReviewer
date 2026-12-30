import joblib
import pandas as pd

from analyzer import analyze_code


model = joblib.load("models/code_detector.pkl")

code = """
def calculate_total(numbers):
    total = 0

    for num in numbers:
        total += num

    return total
"""

features = analyze_code(code)
input_data = pd.DataFrame([features])

prediction = model.predict(input_data)

if prediction[0] == 0:
    print("Code appears Human-written")
else:
    print("Code appears AI-generated")