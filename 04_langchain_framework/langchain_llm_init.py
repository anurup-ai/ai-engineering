import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

print("~" * 50)
print("LANGCHAIN INIT - INVOKE HELLO WORLD")
print("~" * 50)

# Load environment variables
load_dotenv()

# Initialize the chat model
llm = init_chat_model(
    model=os.getenv("ANTHROPIC_MODEL"),
    model_provider="ANTHROPIC",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

# Send a prompt using invoke()
response = llm.invoke("Explain Generative AI in one sentence.")

# Print the response
print("\nLLM Response:")
print(response.content)