import os
from dotenv import load_dotenv
from anthropic import Anthropic

print("~" * 50)
print("ANTHROPIC CLAUDE - HELLO WORLD")
print("~" * 50)

# Load environment variables
load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")

if not api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in .env")

# Initialize Claude client
client = Anthropic(api_key=api_key)

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=200,
    messages=[
        {
            "role": "user",
            "content": "Explain Generative AI in one sentence."
        }
    ]
)

print("\nResponse:")
for block in response.content:
    if block.type == "text":
        print(block.text)