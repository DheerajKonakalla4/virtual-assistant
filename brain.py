# brain.py

import ollama
from config import MODEL_NAME

def generate_response(prompt):
    try:
        response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        options={
            "num_predict": 100   # limits response length
        }
    )

        return response["message"]["content"]
    except Exception as e:
        print("Ollama Error:", e)
        return "Something went wrong."

def classify_intent(command):
    prompt = f"""
    Classify this command into one of these categories:

    open_app
    open_website
    wikipedia
    youtube
    whatsapp
    system_control
    memory
    general

    Command: {command}

    Only return category name.
    """

    response = generate_response(prompt)
    return response.strip().lower()
