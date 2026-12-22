
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a test request
response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Explain what an AI agent is in three simple sentences."
)

# Display the response
print("\nGemini Response:")
print(response.output_text)

client.close()
