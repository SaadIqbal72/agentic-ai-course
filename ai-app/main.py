import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)

try:
    def ask_ai(question):
        response = client.interactions.create(
            model="gemini-3.5-flash",
            input=question
        )
        return response.output_text

    while True:
        customer_question = input("You: ")

        if customer_question.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        answer_question = ask_ai(customer_question)
        print("Chatbot:", answer_question)

except Exception as error:
    print("Something went wrong", error)