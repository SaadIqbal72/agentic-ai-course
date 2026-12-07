import os
import sys
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Let the Windows terminal print emojis and Urdu characters
sys.stdout.reconfigure(encoding="utf-8")

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)

SYSTEM_PROMPT = """
You are a helpful Python programming teacher.

Rules:
- Explain concepts in simple English.
- Use Roman Urdu for difficult concepts.
- Give practical coding examples.
- Be friendly and patient.
- Remember relevant information from the conversation.
"""

# Store conversation history
conversation_history = []


def ask_ai(question):
    # Add user message
    conversation_history.append({
        "role" : "user",
        "parts" : [{"text": question}],
    })

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        config={"system_instruction": SYSTEM_PROMPT},
        contents=conversation_history
    )

    answer = response.text

    # Save AI response (Gemini calls the AI's role "model")
    conversation_history.append({
        "role" : "model",
        "parts" : [{"text": answer}]
    })

    return answer

while True:
    customer_question = input("You: ")

    if customer_question.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    try:
        answer = ask_ai(customer_question)
        print("\nChatbot:", answer)

    except Exception as error:
        print("Something went wrong", error)

    # answer_question = ask_ai(customer_question)
    # print("Chatbot:", answer_question)

