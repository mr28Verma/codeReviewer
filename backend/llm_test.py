import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Explain Python functions in simple English"
        }
    ]
)

print("\nResponse:\n")
print(response["message"]["content"])