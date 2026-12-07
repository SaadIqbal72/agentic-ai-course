import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "gemini-3.5-flash"

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
