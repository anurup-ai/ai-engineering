import os
from dotenv import load_dotenv
from google import genai

print("~" * 50)
print("GOOGLE GEMINI - HELLO WORLD")
print("~" * 50)

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain Generative AI in one sentence."
)

print("\nResponse:")
print(response.text)