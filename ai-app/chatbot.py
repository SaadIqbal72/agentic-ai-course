from config import client, MODEL_NAME
from prompts import SYSTEM_PROMPT

# Store conversation history
conversation_history = []


def ask_ai(question):
    # Add user message
    conversation_history.append({
        "role": "user",
        "parts": [{"text": question}],
    })

    response = client.models.generate_content(
        model=MODEL_NAME,
        config={
            "system_instruction": SYSTEM_PROMPT
        },
        contents=conversation_history,
    )

    answer = response.text

    # Save AI response (Gemini calls the AI's role "model")
    conversation_history.append({
        "role": "model",
        "parts": [{
            "text": answer
        }],
    })

    return answer
