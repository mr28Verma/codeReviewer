
import joblib
import pandas as pd
import ollama

from backend.analyzer import analyze_code


class AiAgent:

    def __init__(self):
        self.model = joblib.load("models/code_detector.pkl")

    def analyze(self, code):

        # Step 1: Extract code features
        features = analyze_code(code)

        # Step 2: Prepare input for ML model
        input_data = pd.DataFrame([features])

        # Step 3: Predict code category
        prediction = self.model.predict(input_data)

        # Step 4: Get class probabilities
        probability = self.model.predict_proba(input_data)[0]

        class_probabilities = dict(
            zip(self.model.classes_, probability)
        )

        # Step 5: Calculate percentages
        human_percentage = round(
            float(class_probabilities.get(0, 0)) * 100, 2
        )

        ai_percentage = round(
            float(class_probabilities.get(1, 0)) * 100, 2
        )

        confidence = float(max(probability))

        label = (
            "Human-written"
            if prediction[0] == 0
            else "AI-generated"
        )

        # Step 6: Generate Llama explanation
        prompt = f"""
You are CodeOrigin AI, a programming code analysis assistant.

Analyze the submitted source code using the information provided.

Prediction: {label}
Human-written score: {human_percentage}%
AI-generated score: {ai_percentage}%
Model confidence score: {confidence:.2%}

Extracted code features:
{features}

Your tasks:
1. Explain the prediction in simple English.
2. Discuss the extracted code features.
3. Explain possible indicators of AI-generated or human-written code.
4. Mention the limitations of this analysis.
5. Never claim that authorship is proven.

Keep the explanation professional and easy to understand.

Remember: These percentages are model scores, not verified
proportions of human-written and AI-generated code.
"""

        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        explanation = response["message"]["content"]

        # Step 7: Create final report
        result = {
            "prediction": label,
            "confidence": confidence,
            "human_percentage": human_percentage,
            "ai_percentage": ai_percentage,
            "features": features,
            "explanation": explanation
        }

        return result


if __name__ == "__main__":

    agent = AiAgent()

    sample_code = """
def calculate_total(numbers):
    total = 0

    for num in numbers:
        total += num

    return total
"""

    report = agent.analyze(sample_code)

    print("\n========== CODEORIGIN AI REPORT ==========")

    print("\nPrediction:", report["prediction"])
    print("Confidence:", report["confidence"])

    print("\nHuman-written:", report["human_percentage"], "%")
    print("AI-generated:", report["ai_percentage"], "%")

    print("\nFeatures:")
    print(report["features"])

    print("\nExplanation:")
    print(report["explanation"])
