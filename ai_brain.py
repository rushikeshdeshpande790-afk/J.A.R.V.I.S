import ollama

def ask_ai(prompt):
    try:
        response = ollama.chat(
            model="phi",
            messages=[
                {"role": "system", "content": "You are Jarvis, a helpful AI assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response["message"]["content"].strip()
    except Exception as e:
        print("AI error:", e)
        return "I am having trouble thinking right now."
