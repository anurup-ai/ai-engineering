
import os
import json

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model


# --------------------------------------------------
# INITIALIZATION
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")
MODEL_NAME = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")

if not api_key:
    raise ValueError("ANTHROPIC_API_KEY not found in .env")

# Initialize Claude using LangChain
model = init_chat_model(
    model=MODEL_NAME,
    model_provider="anthropic",
    api_key=api_key,
    temperature=0
)

# Common input for all prompting techniques
CUSTOMER_REVIEW = """
The product quality is excellent, but delivery was delayed.
Customer support was very helpful.
"""


def call_llm(messages):
    """Invoke Claude and return the generated text."""

    response = model.invoke(messages)

    return response.content


# --------------------------------------------------
# 01. ZERO-SHOT PROMPTING
# --------------------------------------------------

def zero_shot_prompting():

    print("\n01. ZERO-SHOT PROMPTING")

    response = call_llm([
        (
            "human",
            f"""
            Classify the sentiment of this customer review.

            Review:
            {CUSTOMER_REVIEW}

            Identify whether the overall sentiment is
            Positive, Negative or Neutral.
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 02. ONE-SHOT PROMPTING
# --------------------------------------------------

def one_shot_prompting():

    print("\n02. ONE-SHOT PROMPTING")

    response = call_llm([
        (
            "human",
            f"""
            Classify the sentiment of customer reviews.

            Example:

            Review:
            "The product is amazing and delivery was very fast."

            Sentiment: Positive

            Now classify this review:

            Review:
            {CUSTOMER_REVIEW}

            Sentiment:
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 03. FEW-SHOT PROMPTING
# --------------------------------------------------

def few_shot_prompting():

    print("\n03. FEW-SHOT PROMPTING")

    response = call_llm([
        (
            "human",
            f"""
            Classify the sentiment of customer reviews.

            Examples:

            Review: "Excellent product and fast delivery."
            Sentiment: Positive

            Review: "Poor quality and terrible support."
            Sentiment: Negative

            Review: "The product is average and delivery was normal."
            Sentiment: Neutral

            Now classify this review:

            Review:
            {CUSTOMER_REVIEW}

            Sentiment:
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 04. ROLE-BASED PROMPTING
# --------------------------------------------------

def role_based_prompting():

    print("\n04. ROLE-BASED PROMPTING")

    response = call_llm([
        (
            "system",
            """
            You are an experienced customer experience analyst.

            Your responsibility is to analyze customer feedback
            and identify customer sentiment accurately.
            """
        ),
        (
            "human",
            f"""
            Analyze the sentiment of this customer review.

            Review:
            {CUSTOMER_REVIEW}

            Classify the overall sentiment as
            Positive, Negative or Neutral.
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 05. CONTEXTUAL PROMPTING
# --------------------------------------------------

def contextual_prompting():

    print("\n05. CONTEXTUAL PROMPTING")

    response = call_llm([
        (
            "human",
            f"""
            Context:

            We are analyzing customer reviews for an e-commerce
            company.

            Reviews may contain feedback about:
            - Product quality
            - Delivery experience
            - Customer support

            A review can contain both positive and negative feedback.
            Consider all aspects before determining overall sentiment.

            Review:
            {CUSTOMER_REVIEW}

            Classify the overall sentiment as
            Positive, Negative or Neutral.
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 06. STRUCTURED OUTPUT PROMPTING
# --------------------------------------------------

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


def structured_output_prompting():

    print("\n06. STRUCTURED OUTPUT PROMPTING")

    # Create a structured-output version of the model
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


# --------------------------------------------------
# 07. REASONING PROMPTING
# --------------------------------------------------

def reasoning_prompting():

    print("\n07. REASONING PROMPTING")

    response = call_llm([
        (
            "human",
            f"""
            Analyze the sentiment of this customer review.

            Review:
            {CUSTOMER_REVIEW}

            Identify:
            1. Positive aspects
            2. Negative aspects
            3. Overall sentiment

            Provide a brief explanation supporting your conclusion.
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 08. CONSTRAINT-BASED PROMPTING
# --------------------------------------------------

def constraint_based_prompting():

    print("\n08. CONSTRAINT-BASED PROMPTING")

    response = call_llm([
        (
            "human",
            f"""
            Classify the sentiment of this customer review.

            Review:
            {CUSTOMER_REVIEW}

            Constraints:
            1. Sentiment must be Positive, Negative or Neutral.
            2. Explanation must contain a maximum of 20 words.
            3. Use simple English.
            4. Return only sentiment and explanation.
            """
        )
    ])

    print(response)


# --------------------------------------------------
# 09. PROMPT CHAINING
# --------------------------------------------------

def prompt_chaining():

    print("\n09. PROMPT CHAINING")

    # Step 1: Analyze the review
    analysis = call_llm([
        (
            "human",
            f"""
            Analyze this customer review.

            Review:
            {CUSTOMER_REVIEW}

            Identify:
            1. Positive aspects
            2. Negative aspects
            """
        )
    ])

    print("\nStep 1 - Review Analysis:")
    print(analysis)

    # Step 2: Use the previous output as input
    classification = call_llm([
        (
            "human",
            f"""
            Based on the following review analysis,
            classify the overall customer sentiment as
            Positive, Negative or Neutral.

            Review:
            {CUSTOMER_REVIEW}

            Analysis:
            {analysis}

            Provide the final sentiment and a brief explanation.
            """
        )
    ])

    print("\nStep 2 - Sentiment Classification:")
    print(classification)

# --------------------------------------------------
# 10. SYSTEM VS USER PROMPTS
# --------------------------------------------------

def system_vs_user_prompts():

    print("\n11. SYSTEM VS USER PROMPTS")

    response = call_llm([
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
            f"""
            Analyze this customer review:

            {CUSTOMER_REVIEW}
            """
        )
    ])

    print(response)


# --------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    print("~" * 60)
    print("PROMPT ENGINEERING TECHNIQUES")
    print("MODEL: CLAUDE VIA LANGCHAIN")
    print("THEME: CUSTOMER SENTIMENT ANALYSIS")
    print("~" * 60)

    zero_shot_prompting()
    one_shot_prompting()
    few_shot_prompting()
    role_based_prompting()
    contextual_prompting()
    structured_output_prompting()
    reasoning_prompting()
    constraint_based_prompting()
    prompt_chaining()
    system_vs_user_prompts()

    print("\n" + "~" * 60)
    print("PROMPT ENGINEERING DEMO COMPLETED")
    print("~" * 60)
