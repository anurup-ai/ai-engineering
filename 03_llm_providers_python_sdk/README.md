# LLM Providers – Python SDK

A collection of practical Python examples demonstrating how to interact with different Large Language Model (LLM) providers using their Python SDKs and OpenAI-compatible APIs.

This project explores two approaches:

1. **Provider-specific SDKs** – Use the official Python SDK provided by the LLM vendor.
2. **OpenAI-compatible APIs** – Use the OpenAI Python SDK to communicate with providers that expose an OpenAI-compatible API endpoint.

The examples use a common prompt:

> Explain Generative AI in one sentence.

This makes it easier to understand how different providers and interfaces can be used to generate responses from Python applications.

## 1. Learning Objectives

After exploring this project, you should understand:

- How to connect Python applications to different LLM providers.
- How to use the OpenAI Python SDK.
- How to use the Google Gen AI SDK.
- How to use the Anthropic Python SDK.
- How to interact with locally hosted models using Ollama.
- How OpenAI-compatible API endpoints work.
- How to manage API keys using environment variables.
- How to generate responses using different provider interfaces.

## 2. Project Structure

```text
03_llm_providers_python_sdk/
│
├── openai_llm.py
├── gemini_llm.py
├── claude_llm.py
├── ollama_llm.py
│
├── openai_api_gemini_llm.py
├── openai_api_claude_llm.py
├── openai_api_ollama_llm.py
│
├── requirements.txt
├── .env.example
├── .env
├── .gitignore
│
└── README.md
```

### Python Files

| File                       | Description                                                                                       |
| -------------------------- | ------------------------------------------------------------------------------------------------- |
| `openai_llm.py`            | Connects to OpenAI using the official OpenAI Python SDK and Responses API.                        |
| `gemini_llm.py`            | Connects to Google Gemini using the Google Gen AI SDK.                                            |
| `claude_llm.py`            | Connects to Anthropic Claude using the Anthropic Python SDK.                                      |
| `ollama_llm.py`            | Connects to a locally running Ollama model using the Ollama Python library.                       |
| `openai_api_gemini_llm.py` | Connects to Gemini through its OpenAI-compatible API endpoint using the OpenAI SDK.               |
| `openai_api_claude_llm.py` | Connects to Claude through an OpenAI-compatible API endpoint using the OpenAI SDK.                |
| `openai_api_ollama_llm.py` | Connects to a local Ollama model through its OpenAI-compatible API endpoint using the OpenAI SDK. |

## 3. Understanding the Two Approaches

### Approach 1: Provider-Specific SDKs

Each provider offers its own Python SDK and client interface.

| Provider         | Python SDK     | Client         |
| ---------------- | -------------- | -------------- |
| OpenAI           | `openai`       | `OpenAI`       |
| Google Gemini    | `google-genai` | `genai.Client` |
| Anthropic Claude | `anthropic`    | `Anthropic`    |
| Ollama           | `ollama`       | `chat`         |

For example, the OpenAI implementation uses:

```python
from openai import OpenAI

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-6-luna",
    input="Explain Generative AI in one sentence."
)

print(response.output_text)
```

The SDK provides provider-specific methods and response structures.

### Approach 2: OpenAI-Compatible APIs

Some providers expose API endpoints that follow the OpenAI API request format.

This allows developers to use the OpenAI Python SDK while connecting to a different provider by configuring the API key and `base_url`.

For example:

```python
from openai import OpenAI

client = OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-3.5-flash",
    messages=[
        {
            "role": "user",
            "content": "Explain Generative AI in one sentence."
        }
    ]
)

print(response.choices[0].message.content)
```

The SDK interface is similar, but the endpoint, authentication, supported models, and API capabilities depend on the provider.

## 4. Prerequisites

- Python installed.
- Internet connectivity for cloud-based providers.
- API keys for the cloud providers you want to test.
- Ollama installed and running if you want to test local models.

The project uses the following Python dependencies:

```text
openai
google-genai
anthropic
ollama
python-dotenv
```

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd 03_llm_providers_python_sdk
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your actual API keys:

```env
# OpenAI
OPENAI_API_KEY=your_openai_api_key

# Google Gemini
GEMINI_API_KEY=your_gemini_api_key

# Anthropic Claude
ANTHROPIC_API_KEY=your_anthropic_api_key
```

**Security:** Never commit `.env` or expose API keys in source code, screenshots, or public repositories. The project's `.gitignore` excludes `.env`.

## 6. Running the Examples

Run each example independently from the project directory.

### 6.1 OpenAI – Official SDK

File: `openai_llm.py`

```bash
python openai_llm.py
```

Implementation highlights:

- Loads `OPENAI_API_KEY` from `.env`.
- Initializes the OpenAI client.
- Uses the Responses API.
- Prints the generated response using `response.output_text`.

### 6.2 Google Gemini – Official SDK

File: `gemini_llm.py`

```bash
python gemini_llm.py
```

Implementation highlights:

- Loads `GEMINI_API_KEY`.
- Initializes `genai.Client`.
- Calls `client.models.generate_content()`.
- Prints the generated text using `response.text`.

### 6.3 Anthropic Claude – Official SDK

File: `claude_llm.py`

```bash
python claude_llm.py
```

Implementation highlights:

- Loads `ANTHROPIC_API_KEY`.
- Initializes the Anthropic client.
- Calls `client.messages.create()`.
- Sets `max_tokens=200`.
- Iterates through the response content blocks and prints text blocks.

### 6.4 Ollama – Python SDK

File: `ollama_llm.py`

```bash
python ollama_llm.py
```

Implementation highlights:

- Uses the Ollama Python library.
- Calls the locally running Ollama service.
- Uses the `qwen3.5:9b` model.
- Prints the generated response from `response.message.content`.

Before running this example, ensure Ollama is installed and running, and the model is available locally.

For example:

```bash
ollama pull qwen3.5:9b
```

### 6.5 Gemini – OpenAI-Compatible API

File: `openai_api_gemini_llm.py`

```bash
python openai_api_gemini_llm.py
```

Implementation highlights:

- Uses the OpenAI Python SDK.
- Configures Google's OpenAI-compatible API endpoint.
- Uses `GEMINI_API_KEY` for authentication.
- Calls `client.chat.completions.create()`.

Endpoint configured in the example:

```text
https://generativelanguage.googleapis.com/v1beta/openai/
```

### 6.6 Claude – OpenAI-Compatible API

File: `openai_api_claude_llm.py`

```bash
python openai_api_claude_llm.py
```

Implementation highlights:

- Uses the OpenAI Python SDK.
- Configures the Anthropic API endpoint.
- Uses `ANTHROPIC_API_KEY`.
- Calls the Chat Completions interface.

Endpoint configured in the example:

```text
https://api.anthropic.com/v1/
```

### 6.7 Ollama – OpenAI-Compatible API

File: `openai_api_ollama_llm.py`

```bash
python openai_api_ollama_llm.py
```

Implementation highlights:

- Uses the OpenAI Python SDK.
- Configures the local Ollama OpenAI-compatible endpoint.
- Uses `qwen3.5:9b`.
- Calls `client.chat.completions.create()`.

Endpoint configured in the example:

```text
http://localhost:11434/v1
```

No cloud API key is configured in this example because it connects to the local Ollama service.

## 7. Comparing the Implementations

| Provider | Direct SDK      | OpenAI-Compatible API      |
| -------- | --------------- | -------------------------- |
| OpenAI   | `openai_llm.py` | Not included               |
| Gemini   | `gemini_llm.py` | `openai_api_gemini_llm.py` |
| Claude   | `claude_llm.py` | `openai_api_claude_llm.py` |
| Ollama   | `ollama_llm.py` | `openai_api_ollama_llm.py` |

The examples demonstrate that different providers can expose different SDK interfaces while offering a similar way to send prompts and receive generated text.

OpenAI-compatible APIs can make it easier to reuse familiar client code across providers, but compatibility does not guarantee that every provider supports every OpenAI API feature.

## 8. Expected Output

Each script prints a heading followed by a generated response.

Example:

```text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
OPENAI LLM - HELLO WORLD
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Response:
Generative AI is a type of artificial intelligence
that creates new content based on learned patterns.
```

The actual response will vary depending on the model, provider, and generation settings.

## 9. Important Notes and Troubleshooting

### API Key Errors

If an environment variable is missing, the direct OpenAI, Gemini, and Claude examples raise a `ValueError` when checking their respective keys.

Check that:

- `.env` exists in the working directory.
- The variable names match the Python code.
- The API key is valid.
- The provider account has the required API access.

The OpenAI-compatible Claude and Gemini scripts read their keys directly but do not contain the same explicit missing-key validation.

### Model Not Found

A model identifier must be supported by the configured provider or local model server.

If a model is unavailable, verify the identifier and your account's model access.

### Ollama Connection Errors

For local Ollama examples:

- Ensure Ollama is installed.
- Ensure the Ollama service is running.
- Verify that the model has been pulled.
- Check that the configured endpoint is reachable.

### Dependency Issues

Install or update the project dependencies:

```bash
pip install -r requirements.txt
```

## 10. Key Takeaways

- Python applications can connect to multiple LLM providers.
- Provider-specific SDKs expose their own client methods and response structures.
- OpenAI-compatible endpoints allow the OpenAI SDK to communicate with other compatible providers.
- API keys should be managed through environment variables.
- Ollama allows developers to experiment with locally hosted models.
- The choice between a direct SDK and a compatible API depends on provider features, compatibility, and application requirements.

## 11. Further Learning

Explore the following topics after completing these examples:

- Chat Completions API vs Responses API.
- System, user, and assistant messages.
- Streaming LLM responses.
- Temperature and other generation parameters.
- Structured outputs and JSON mode.
- Function calling and tool use.
- Embeddings and vector databases.
- RAG (Retrieval-Augmented Generation).
- LangChain and LangGraph.

---

**Experiment with different providers. Compare their SDKs. Build a consistent foundation for Python-based AI applications.**
