# LangChain Framework – Getting Started

A practical introduction to using the **LangChain framework** to interact with Large Language Models (LLMs) through Python.

This project demonstrates two ways to initialize and invoke an LLM using LangChain with Anthropic Claude.

The examples use the same prompt:

> Explain Generative AI in one sentence.

The objective is to understand how LangChain provides an abstraction layer between Python applications and LLM providers.

## 1. Learning Objectives

After completing this project, you should understand:

- What LangChain is and why it is used.
- How to initialize an LLM using LangChain.
- How to use provider-specific integrations.
- How to use the unified `init_chat_model()` interface.
- How to invoke an LLM using `invoke()`.
- How to load API keys and model configuration from environment variables.
- How LangChain simplifies interaction with different LLM providers.

## 2. Project Structure

```text
04_langchain_framework/
│
├── langchain_llm.py
├── langchain_llm_init.py
│
├── requirements.txt
├── .env.example
├── .env
├── .gitignore
│
└── README.md
```

| File                    | Description                                                                 |
| ----------------------- | --------------------------------------------------------------------------- |
| `langchain_llm.py`      | Initializes Claude using the `ChatAnthropic` integration.                   |
| `langchain_llm_init.py` | Initializes Claude using LangChain's unified `init_chat_model()` interface. |
| `requirements.txt`      | Lists Python dependencies.                                                  |
| `.env.example`          | Provides an example environment-variable configuration.                     |
| `.env`                  | Stores local API credentials and configuration.                             |
| `.gitignore`            | Excludes environment files, virtual environments, and Python cache files.   |

## 3. What is LangChain?

**LangChain** is a framework for developing applications powered by Large Language Models.

It provides reusable abstractions and integrations for building LLM-powered workflows.

Some important LangChain capabilities include:

- Model integrations.
- Prompt templates.
- Output parsers.
- Chains and runnable components.
- Tool integration.
- Retrieval-Augmented Generation (RAG).
- Agent development.
- Conversation and application workflows.

Instead of implementing every provider interaction independently, developers can use LangChain's common interfaces.

## 4. Prerequisites

- Python installed.
- An Anthropic API key.
- Internet connectivity.
- Basic understanding of Python.
- Familiarity with LLM APIs is helpful.

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd 04_langchain_framework
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on macOS/Linux:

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

Copy the example file:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your Anthropic credentials and model identifier:

```env
ANTHROPIC_API_KEY=your_anthropic_api_key
ANTHROPIC_MODEL=your_supported_claude_model
```

The two Python examples read these environment variables:

- `ANTHROPIC_API_KEY`
- `ANTHROPIC_MODEL`

**Security:** Never commit `.env` or expose your API key in a public repository. The project's `.gitignore` already excludes `.env`.

## 6. Understanding the Implementations

### 6.1 Using ChatAnthropic

File: `langchain_llm.py`

This example uses the provider-specific LangChain integration for Anthropic.

Import:

```python
from langchain_anthropic import ChatAnthropic
```

Model initialization:

```python
llm = ChatAnthropic(
    model=os.getenv("ANTHROPIC_MODEL"),
    api_key=os.getenv("ANTHROPIC_API_KEY")
)
```

Invoke the model:

```python
response = llm.invoke(
    "Explain Generative AI in one sentence."
)
```

Print the response:

```python
print(response.content)
```

**Key concepts:**

- `ChatAnthropic` is the LangChain integration for Anthropic chat models.
- The model identifier and API key are loaded from environment variables.
- `invoke()` sends the input to the model.
- The returned response is a message object.
- `response.content` contains the generated text.

Run the example:

```bash
python langchain_llm.py
```

### 6.2 Using init_chat_model()

File: `langchain_llm_init.py`

This example uses LangChain's unified model initialization interface.

Import:

```python
from langchain.chat_models import init_chat_model
```

Initialize the model:

```python
llm = init_chat_model(
    model=os.getenv("ANTHROPIC_MODEL"),
    model_provider="ANTHROPIC",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)
```

Invoke the model:

```python
response = llm.invoke(
    "Explain Generative AI in one sentence."
)
```

Print the response:

```python
print(response.content)
```

**Key concepts:**

- `init_chat_model()` provides a unified way to initialize chat models.
- `model` specifies the model identifier.
- `model_provider` identifies the provider.
- `api_key` supplies authentication.
- `invoke()` provides the same basic invocation pattern.

Run the example:

```bash
python langchain_llm_init.py
```

## 7. ChatAnthropic vs init_chat_model()

Both examples perform the same task but use different initialization approaches.

| Feature            | ChatAnthropic          | init_chat_model                   |
| ------------------ | ---------------------- | --------------------------------- |
| Integration        | Provider-specific      | Unified interface                 |
| Import             | `langchain_anthropic`  | `langchain.chat_models`           |
| Initialization     | `ChatAnthropic()`      | `init_chat_model()`               |
| Provider selection | Implied by integration | Explicit through `model_provider` |
| Invocation         | `invoke()`             | `invoke()`                        |
| Response access    | `response.content`     | `response.content`                |

### When Should You Use Each?

**ChatAnthropic**

Useful when you want to work directly with Anthropic-specific integration features and configuration.

**init_chat_model()**

Useful when you want a common initialization interface across multiple model providers.

It can make it easier to switch providers without rewriting the entire model initialization workflow.

## 8. Understanding invoke()

Both examples use:

```python
response = llm.invoke(
    "Explain Generative AI in one sentence."
)
```

`invoke()` is a standard LangChain Runnable interface for executing a component with an input.

For a chat model, the returned value is typically an AI message.

For example:

```python
print(response.content)
```

This extracts the generated text from the response.

The same invocation interface is useful when building larger LangChain workflows involving prompts, models, and output parsers.

## 9. Expected Output

Both scripts print a heading followed by the generated response.

Example:

```text
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
LANGCHAIN - INVOKE HELLO WORLD
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

LLM Response:
Generative AI is a type of artificial intelligence
that creates new content based on learned patterns.
```

The actual response will depend on the selected Claude model and its generated output.

## 10. Important Notes and Troubleshooting

### Missing API Key

If the API key is missing or invalid, the request may fail.

Check that:

- `.env` exists in the project directory.
- `ANTHROPIC_API_KEY` is correctly configured.
- The key is valid and has API access.

### Model Identifier

The `ANTHROPIC_MODEL` variable must contain a model identifier supported by Anthropic.

Check the provider's current model documentation if the API reports that the model is unavailable.

### Dependency Errors

Install the project dependencies:

```bash
pip install -r requirements.txt
```

If the environment has conflicting packages, recreate the virtual environment and reinstall dependencies.

## 11. Key Takeaways

- LangChain provides abstractions for building LLM-powered applications.
- `ChatAnthropic` is a provider-specific integration.
- `init_chat_model()` provides a unified model initialization interface.
- Both approaches support the `invoke()` method.
- Chat model responses expose generated text through `response.content`.
- Environment variables help separate credentials and configuration from application code.
- LangChain provides a foundation for more advanced workflows such as RAG, chains, and agents.

## 12. Further Learning

After completing these examples, explore:

1. Prompt templates using `ChatPromptTemplate`.
2. System, Human, and AI messages.
3. Output parsers.
4. LCEL (LangChain Expression Language).
5. Chains and runnable components.
6. Streaming LLM responses.
7. Conversation history and memory management.
8. RAG using vector databases.
9. Tools and agents.
10. LangGraph for stateful and multi-step agent workflows.

---

**Learn the abstractions. Understand the integrations. Build LLM applications with LangChain.**
