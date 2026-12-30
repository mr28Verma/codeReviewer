
from pathlib import Path

import joblib
import pandas as pd
import ollama

from analyzer import analyze_code


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "code_detector.pkl"


FEATURE_DESCRIPTIONS = {
    "total_lines": "Total number of code lines",
    "blank_lines": "Number of blank lines",
    "comment_lines": "Number of comment lines",
    "functions": "Number of functions",
    "classes": "Number of classes",
    "loops": "Number of loops",
    "conditions": "Number of conditional statements",
    "imports": "Number of import statements",
    "variables": "Number of variable assignments",
    "average_function_length": "Average function length",
    "average_function_name_length": "Average function name length",
    "average_variable_name_length": "Average variable name length",
    "snake_case_names": "Number of snake_case names",
    "camel_case_names": "Number of camelCase names",
    "single_letter_names": "Number of single-letter names",
    "descriptive_names": "Number of descriptive names",
    "return_statements": "Number of return statements",
    "exception_handling": "Exception handling usage",
    "decorators": "Number of decorators",
    "comprehensions": "Number of comprehensions",
    "lambda_expressions": "Number of lambda expressions",
    "boolean_operations": "Number of boolean operations",
    "nested_blocks": "Number of nested control blocks",
    "average_line_length": "Average length of code lines",
    "duplicate_lines": "Number of duplicate lines"
}


class AiAgent:

    def __init__(self):

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model not found: {MODEL_PATH}"
            )

        self.model = joblib.load(MODEL_PATH)

        print("ML model loaded successfully!")

    def analyze(self, code):

        # Extract code features
        features = analyze_code(code)

        # Keep the same feature order used during training
        if hasattr(self.model, "feature_names_in_"):
            feature_columns = list(self.model.feature_names_in_)
            input_data = pd.DataFrame(
                [{name: features[name] for name in feature_columns}]
            )
        else:
            input_data = pd.DataFrame([features])

        # Predict code authorship
        prediction = self.model.predict(input_data)[0]

        probabilities = self.model.predict_proba(input_data)[0]

        class_probabilities = dict(
            zip(self.model.classes_, probabilities)
        )

        human_percentage = round(
            float(class_probabilities.get(0, 0)) * 100, 2
        )

        ai_percentage = round(
            float(class_probabilities.get(1, 0)) * 100, 2
        )

        confidence = round(float(max(probabilities)), 4)

        label = (
            "Human-written"
            if prediction == 0
            else "AI-generated"
        )

        # Get overall feature importance from Random Forest
        feature_analysis = []

        if hasattr(self.model, "feature_importances_"):

            importances = self.model.feature_importances_

            for name, importance in zip(
                input_data.columns,
                importances
            ):

                feature_analysis.append({
                    "feature": name,
                    "description": FEATURE_DESCRIPTIONS.get(
                        name, name.replace("_", " ").title()
                    ),
                    "value": features[name],
                    "importance": round(float(importance) * 100, 2)
                })

        # Sort features by overall model importance
        feature_analysis.sort(
            key=lambda item: item["importance"],
            reverse=True
        )

        top_features = feature_analysis[:5]

        # Prepare explanation prompt
        
        prompt = f"""
You are CodeOrigin AI.

The model classified this code as: {label}
Human model score: {human_percentage}%
AI model score: {ai_percentage}%

Extracted features:
{features}

Top important features:
{top_features}

Write a short and direct explanation in this exact format:

Why does the model consider this code {label}?

- Function structure: Mention the actual function count and average function length.
- Code formatting: Mention the actual average line length.
- Naming pattern: Mention the actual naming pattern counts.
- Comments: Mention the actual comment count.
- Code structure: Mention loops, conditions and nested blocks.

Conclusion:
In one sentence, explain which detected patterns influenced
the classification and mention the AI model score.

Rules:
- Maximum 100 words.
- Use simple English.
- Only use the supplied feature values.
- Do not invent comparisons or statistics.
- Do not say snake_case or short functions prove AI authorship.
- Do not explain global feature importance.
- Do not add unnecessary headings or paragraphs.
- Mention that these are model indicators, not proof of authorship.
"""

        # Generate explanation using Ollama
        try:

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

        except Exception as error:

            print("Ollama error:", error)

            explanation = (
                f"The model classified this code as {label}. "
                f"Human model score: {human_percentage}%. "
                f"AI model score: {ai_percentage}%. "
                "The prediction is based on extracted code "
                "features such as function length, line length, "
                "naming patterns and code structure. "
                "The top features represent overall model "
                "importance, not individual contributions. "
                "Ollama explanation is currently unavailable. "
                "These experimental scores do not prove authorship."
            )

        return {
            "prediction": label,
            "confidence": confidence,
            "human_percentage": human_percentage,
            "ai_percentage": ai_percentage,
            "features": features,
            "feature_analysis": feature_analysis,
            "top_features": top_features,
            "explanation": explanation
        }
