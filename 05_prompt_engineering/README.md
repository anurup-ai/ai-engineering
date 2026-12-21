# Prompt Engineering

A practical Python project demonstrating **10 Prompt Engineering techniques** using LangChain and Anthropic Claude.

The project uses a common customer sentiment analysis scenario to demonstrate how different prompting techniques influence the way an LLM understands instructions and generates responses.

## 1. Introduction

**Prompt Engineering** is the process of designing and refining instructions provided to Large Language Models (LLMs) to achieve the desired output.

The quality of an LLM response depends on several factors, including:

- Clarity of instructions.
- Context provided.
- Examples included in the prompt.
- Output format and constraints.
- Model capabilities.

### Why is Prompt Engineering Important?

- Helps improve the relevance of generated responses.
- Provides context and direction to LLMs.
- Helps control response structure and format.
- Supports complex workflows through multiple prompts.
- Makes LLM-powered applications more predictable and useful.

## 2. Project Overview

This project demonstrates 10 prompting techniques through a common use case: **Customer Sentiment Analysis**.

### Common Scenario

Consider the following customer review:

```text
The product quality is excellent, but delivery was delayed.
Customer support was very helpful.
```

The objective is to analyze this review and classify its overall sentiment.

The review contains both positive and negative feedback:

- Positive: Product quality and customer support.
- Negative: Delivery delay.

Each prompting technique approaches the same task differently.

## 3. Project Structure

```text
05_prompt_engineering/
│
├── prompting_techniques.py
├── requirements.txt
├── .env.example
├── .env
├── .gitignore
├── .venv/
│
└── README.md
```

| File                      | Description                                                    |
| ------------------------- | -------------------------------------------------------------- |
| `prompting_techniques.py` | Implements all 10 prompting techniques.                        |
| `requirements.txt`        | Lists Python dependencies.                                     |
| `.env.example`            | Example environment-variable configuration.                    |
| `.env`                    | Local environment configuration and credentials.               |
| `.gitignore`              | Excludes secrets, virtual environments and Python cache files. |

## 4. Technology Stack

| Technology          | Purpose                                                                |
| ------------------- | ---------------------------------------------------------------------- |
| Python              | Programming language                                                   |
| LangChain           | LLM application framework                                              |
| LangChain Anthropic | Claude integration                                                     |
| Anthropic Claude    | Language model                                                         |
| Pydantic            | Structured data validation                                             |
| python-dotenv       | Environment variable management                                        |
| scikit-learn        | Listed as a project dependency; not used by the current implementation |
| NumPy               | Listed as a project dependency; not used by the current implementation |

## 5. Environment Setup

### 5.1 Prerequisites

- Python installed.
- An Anthropic API key.
- Internet connectivity.
- Basic understanding of Python and LLMs.

The original project uses `uv` for environment management.

### 5.2 Create a Virtual Environment

```bash
uv venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Alternatively, create the environment using Python:

```bash
python -m venv .venv
```

### 5.3 Install Dependencies

The `requirements.txt` file contains:

```text
langchain
langchain-anthropic
python-dotenv
pydantic
scikit-learn
numpy
```

Install using `uv`:

```bash
uv pip install -r requirements.txt
```

Or use pip:

```bash
pip install -r requirements.txt
```

### 5.4 Configure Environment Variables

Create a local `.env` file.

The Python implementation requires an Anthropic API key and optionally accepts a Claude model identifier.

```env
ANTHROPIC_API_KEY=your_anthropic_api_key
CLAUDE_MODEL=claude-sonnet-4-6
```

The model identifier defaults to `claude-sonnet-4-6` when `CLAUDE_MODEL` is not provided.

**Important:** The supplied `.env.example` currently contains OpenAI and Gemini placeholders as well as Anthropic credentials. The current Python implementation only reads `ANTHROPIC_API_KEY` and `CLAUDE_MODEL`.

Never commit `.env` or expose API credentials in a public repository.

### 5.5 Configure `.gitignore`

The project excludes:

```gitignore
.env
.venv/
venv/
__pycache__/
*.py[cod]
```

## 6. LangChain Model Initialization

The project uses LangChain's `init_chat_model()` function to initialize Claude.

```python
from langchain.chat_models import init_chat_model

model = init_chat_model(
    model=MODEL_NAME,
    model_provider="anthropic",
    api_key=api_key,
    temperature=0
)
```

### Understanding the Configuration

| Parameter        | Description                   |
| ---------------- | ----------------------------- |
| `model`          | Model identifier              |
| `model_provider` | Specifies the model provider  |
| `api_key`        | Anthropic API key             |
| `temperature`    | Controls response variability |

The implementation uses `temperature=0` to make the demonstrations more consistent.

### Common LLM Invocation Function

All prompting techniques reuse the following helper:

```python
def call_llm(messages):
    """Invoke Claude and return the generated text."""

    response = model.invoke(messages)

    return response.content
```

This avoids repeating the model invocation logic in every technique.

## 7. Prompt Engineering Techniques

The project implements the following 10 techniques in `prompting_techniques.py`.

### 7.1 Zero-shot Prompting

Zero-shot prompting means asking the model to perform a task without providing any examples.

The model relies on its existing knowledge and the instructions provided.

**Example:**

```text
Classify the sentiment of this customer review.

Review:
The product quality is excellent, but delivery was delayed.
Customer support was very helpful.

Identify whether the overall sentiment is
Positive, Negative or Neutral.
```

**Learning objective:** Understand how an LLM performs a task using only direct instructions.

### 7.2 One-shot Prompting

One-shot prompting provides one example to demonstrate the expected response.

**Example:**

```text
Classify the sentiment of customer reviews.

Example:

Review:
"The product is amazing and delivery was very fast."

Sentiment: Positive

Now classify this review:

Review:
The product quality is excellent, but delivery was delayed.
Customer support was very helpful.

Sentiment:
```

**Learning objective:** Understand how one example helps guide the model's response.

### 7.3 Few-shot Prompting

Few-shot prompting provides multiple examples to demonstrate the expected pattern.

**Example:**

```text
Classify the sentiment of customer reviews.

Examples:

Review: "Excellent product and fast delivery."
Sentiment: Positive

Review: "Poor quality and terrible support."
Sentiment: Negative

Review: "The product is average and delivery was normal."
Sentiment: Neutral

Now classify this review:

The product quality is excellent, but delivery was delayed.
Customer support was very helpful.
```

**Learning objective:** Understand how multiple examples help the model recognize patterns and classify new inputs.

### 7.4 Role-based Prompting

Role-based prompting assigns a specific role or persona to the LLM.

This helps establish the perspective, expertise and behaviour expected from the model.

**Example:**

```text
System:
You are an experienced customer experience analyst.

Your responsibility is to analyze customer feedback
and identify customer sentiment accurately.

User:
Analyze the sentiment of this customer review.
```

**Learning objective:** Understand how assigning a role influences the model's response.

### 7.5 Contextual Prompting

Contextual prompting provides relevant background information before asking the model to perform a task.

**Example:**

```text
Context:

We are analyzing customer reviews for an e-commerce company.

Reviews may contain feedback about:
- Product quality
- Delivery experience
- Customer support

A review can contain both positive and negative feedback.
Consider all aspects before determining overall sentiment.

Review:
The product quality is excellent, but delivery was delayed.
Customer support was very helpful.

Classify the overall sentiment.
```

**Learning objective:** Understand how background information helps the model interpret the task more accurately.

### 7.6 Structured Output Prompting

Structured output prompting instructs the model to return information in a predefined structure.

Instead of receiving free-form text, we can request a structured response using JSON or a Pydantic model.

**Pydantic Model:**

```python
class SentimentResult(BaseModel):
    overall_sentiment: str = Field(
        description="Overall sentiment: Positive, Negative or Neutral"
    )

    positive_aspects: list[str] = Field(
        description="Positive aspects identified in the review"
    )

    negative_aspects: list[str] = Field(
        description="Negative aspects identified in the review"
    )

    explanation: str = Field(
        description="Brief explanation of the classification"
    )
```

**LangChain Implementation:**

```python
structured_model = model.with_structured_output(SentimentResult)

result = structured_model.invoke(
    f"""
    Analyze this customer review:

    {CUSTOMER_REVIEW}

    Identify the overall sentiment, positive aspects,
    negative aspects and a brief explanation.
    """
)

print(result.model_dump_json(indent=4))
```

**Example Output:**

```json
{
  "overall_sentiment": "Mixed",
  "positive_aspects": ["Product quality", "Customer support"],
  "negative_aspects": ["Delivery delay"],
  "explanation": "The review contains both positive and negative feedback."
}
```

**Learning objective:** Understand how to generate structured, machine-readable responses using LangChain and Pydantic.

Note: The Pydantic field description lists Positive, Negative or Neutral, but the field itself is a string and does not enforce those three values. The example above illustrates a possible response, not a guaranteed model output.

### 7.7 Reasoning Prompting

Reasoning prompting asks the model to analyze relevant aspects of a problem and provide an explanation supporting its conclusion.

**Example:**

```text
Analyze the sentiment of this customer review.

Review:
The product quality is excellent, but delivery was delayed.
Customer support was very helpful.

Identify:
1. Positive aspects
2. Negative aspects
3. Overall sentiment

Provide a brief explanation supporting your conclusion.
```

**Learning objective:** Understand how asking for an explanation can make the response more informative and easier to evaluate.

The example requests a concise explanation; it does not require the model to expose private internal reasoning.

### 7.8 Constraint-based Prompting

Constraint-based prompting defines boundaries and restrictions for the model's response.

These constraints may include word limits, output formats, language, tone and required fields.

**Example:**

```text
Classify the sentiment of this customer review.

Constraints:
1. Sentiment must be Positive, Negative or Neutral.
2. Explanation must contain a maximum of 20 words.
3. Use simple English.
4. Return only sentiment and explanation.
```

**Learning objective:** Understand how explicit constraints help control the generated output.

### 7.9 Prompt Chaining

Prompt chaining breaks a complex task into smaller sequential steps.

The output of one prompt becomes the input of the next prompt.

For our sentiment analysis example:

**Step 1 – Review Analysis**

Identify positive and negative aspects of the customer review.

**Step 2 – Sentiment Classification**

Use the analysis from Step 1 to determine the overall sentiment.

```text
Customer Review
      |
      v
Step 1: Identify Positive and Negative Aspects
      |
      v
Step 2: Classify Overall Sentiment
      |
      v
Final Result
```

**Learning objective:** Understand how multiple LLM calls can be connected to solve a larger task.

The implementation makes two sequential calls to Claude. The second call receives the first call's analysis as part of its prompt.

### 7.10 System vs User Prompts

Chat-based LLMs support different message roles.

Two important roles used in this project are:

| Role   | Purpose                                        |
| ------ | ---------------------------------------------- |
| System | Defines the model's behaviour and instructions |
| Human  | Contains the user's request or input           |

**Example:**

```python
response = model.invoke([
    (
        "system",
        """
        You are a customer sentiment analysis assistant.

        Classify customer reviews into:
        Positive, Negative or Neutral.

        Always provide a brief explanation.
        """
    ),
    (
        "human",
        """
        Analyze this customer review:

        The product quality is excellent, but delivery was delayed.
        Customer support was very helpful.
        """
    )
])
```

**Learning objective:** Understand how system-level instructions and user messages work together in a chat-based application.

## 8. Running the Project

Run the complete program:

```bash
python prompting_techniques.py
```

The main execution block calls all 10 prompting functions:

1. Zero-shot prompting.
2. One-shot prompting.
3. Few-shot prompting.
4. Role-based prompting.
5. Contextual prompting.
6. Structured output prompting.
7. Reasoning prompting.
8. Constraint-based prompting.
9. Prompt chaining.
10. System vs User prompts.

The program uses the same customer review throughout the demonstrations.

**Note:** The complete demonstration makes multiple API calls. Prompt chaining makes two sequential calls, while structured output uses LangChain's Pydantic integration.

## 9. Key Takeaways

- Prompt Engineering is about designing effective instructions for LLMs.
- Zero-shot, one-shot and few-shot prompting differ in the number of examples provided.
- Role-based prompting establishes the model's perspective.
- Contextual prompting provides relevant background information.
- Structured output makes LLM responses easier to consume programmatically.
- Reasoning prompts request explanations supporting a conclusion.
- Constraints help control response format and boundaries.
- Prompt chaining combines multiple LLM calls into a workflow.
- System and user messages serve different purposes.
- LangChain provides reusable interfaces for working with chat models and structured output.

## 10. References

- [LangChain – Models](https://docs.langchain.com/oss/python/langchain/models)
- [LangChain – Anthropic Integration](https://docs.langchain.com/oss/python/integrations/chat/anthropic)
- [LangChain – Structured Output](https://docs.langchain.com/oss/python/langchain/structured-output)
- [Anthropic Documentation](https://docs.anthropic.com/)

---

**Understand the techniques. Experiment with prompts. Build better LLM applications.**
