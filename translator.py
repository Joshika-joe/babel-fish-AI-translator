import ollama

def translate(text, target_language):

    prompt = f"""
You are a professional translator.

Translate the given text into {target_language}.
Return ONLY the translated sentence.
Do NOT explain anything.

Text: {text}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]