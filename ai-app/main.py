import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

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
        "content" : question,
    })
    
    response = client.responses.create(
        model="gemini-3.5-flash",
        instruction = SYSTEM_PROMPT,
        input=conversation_history
    )

    answer = response.output_text

    # Save AI response
    conversation_history.append({
        "role" : "assistant",
        "content" : answer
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

