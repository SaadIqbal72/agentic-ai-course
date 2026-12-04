
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Send request to Gemini
try:
    def ask_ai(question):

        response = client.interactions.create(
            model="gemini-3.5-flash",
            input=question
        )

        return response.output_text


    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        answer = ask_ai(user_input)

        print("Chatbot:", answer)
        
except Exception as error:
    print("Something went wrong:", error)