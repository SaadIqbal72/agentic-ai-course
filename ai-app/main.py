from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create AI client
client = OpenAI()

# Send prompt to AI
response = client.responses.create(
    model="gpt-6.2-astra",
    input="Explain Python functions in simple English with an example."
)

# Display AI response
print(response.output_text)