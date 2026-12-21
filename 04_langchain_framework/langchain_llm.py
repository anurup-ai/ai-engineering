import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

print("~" * 50)
print("LANGCHAIN - INVOKE HELLO WORLD")
print("~" * 50)

# Load environment variables
load_dotenv()

# Initialize the chat model
llm = ChatAnthropic(
    model=os.getenv("ANTHROPIC_MODEL"),
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

# Send a prompt using invoke()
response = llm.invoke("Explain Generative AI in one sentence.")

# Print the response
print("\nLLM Response:")
print(response.content)