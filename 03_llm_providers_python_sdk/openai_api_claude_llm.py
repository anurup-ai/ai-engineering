import os
from dotenv import load_dotenv
from openai import OpenAI

print("~" * 50)
print("ANTHROPIC CLAUDE LLM & OPEN AI API")
print("~" * 50)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    base_url="https://api.anthropic.com/v1/"
)

response = client.chat.completions.create(
    model="claude-haiku-5-5",
    messages=[
        {"role": "user", "content": "Explain Generative AI in one sentence."}
    ]
)

print("\nResponse:")
print(response.choices[0].message.content)