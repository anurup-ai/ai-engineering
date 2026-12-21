from ollama import chat

print("~" * 50)
print("OLLAMA LOCAL LLM - HELLO WORLD")
print("~" * 50)

# Send a prompt to a locally running model
response = chat(
    model="qwen3.5:9b",
    messages=[
        {
            "role": "user",
            "content": "Explain Generative AI in one sentence."
        }
    ]
)

# Print the generated response
print("\nResponse:")
print(response.message.content)