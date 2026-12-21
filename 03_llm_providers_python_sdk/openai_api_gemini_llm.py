import os
from dotenv import load_dotenv
from openai import OpenAI

print("~" * 50)
print("GEMINI LLM & OPEN AI API")
print("~" * 50)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-3.5-flash",
    messages=[
        {"role": "user", "content": "Explain Generative AI in one sentence."}
    ]
)

print("\nResponse:")
print(response.choices[0].message.content)