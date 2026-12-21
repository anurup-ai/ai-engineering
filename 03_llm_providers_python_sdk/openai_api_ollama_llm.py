import os
from dotenv import load_dotenv
from openai import OpenAI

print("~" * 50)
print("OLLAMA CLAUDE LLM & OPEN AI API")
print("~" * 50)

load_dotenv()

client = OpenAI(
    base_url="http://localhost:11434/v1"
)

response = client.chat.completions.create(
    model="qwen3.5:9b",
    messages=[
        {"role": "user", "content": "Explain Generative AI in one sentence."}
    ]
)

print("\nResponse:")
print(response.choices[0].message.content)