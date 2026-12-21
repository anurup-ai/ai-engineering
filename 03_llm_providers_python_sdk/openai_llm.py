import os
from dotenv import load_dotenv
from openai import OpenAI

print("~" * 50)
print("OPENAI LLM - HELLO WORLD")
print("~" * 50)

# Load environment variables
load_dotenv()

# Initialize OpenAI client
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env")

client = OpenAI(api_key=api_key)

# Send a prompt to the model
response = client.responses.create(
    model="gpt-6-luna",
    input="Explain Generative AI in one sentence."
)

print("\nResponse:")
print(response.output_text)