
import os
from dotenv import load_dotenv

from langchain.chat_models import init_chat_model
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

API_KEY = os.getenv("ANTHROPIC_API_KEY")
MODEL_NAME = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")

if not API_KEY:
    raise ValueError("ANTHROPIC_API_KEY is missing in .env file")

model = init_chat_model(
    model=MODEL_NAME,
    model_provider="anthropic",
    api_key=API_KEY,
    temperature=0
)


def call_llm(prompt):
    """Send a prompt to Claude and return the response."""
    response = model.invoke(prompt)
    return response.content.strip()


# ============================================================
# 01. MANUAL EVALUATION
# Scenario: Customer asks about a delayed income tax refund.
# Evaluation: A human reviews the generated response.
# ============================================================

def manual_evaluation():

    print("\n" + "=" * 60)
    print("01. MANUAL EVALUATION")
    print("=" * 60)

    taxpayer_query = (
        "I filed my income tax return several weeks ago, "
        "but my refund has not been credited to my bank account. "
        "What should I check?"
    )

    prompt = f"""
    You are an Income Tax Helpdesk assistant.

    Answer the taxpayer's question in 2-3 sentences.
    Give practical next steps.
    Do not assume the taxpayer's refund is approved.
    Do not invent processing timelines.

    Taxpayer question:
    {taxpayer_query}
    """

    generated_answer = call_llm(prompt)

    print("\nTaxpayer Question:")
    print(taxpayer_query)

    print("\nAI Generated Answer:")
    print(generated_answer)

    print("\nHuman Evaluation")
    print("Review the answer for:")
    print("- Accuracy")
    print("- Relevance")
    print("- Practical usefulness")
    print("- Clarity")

    rating = int(input("\nEnter your rating (1-5): "))

    feedback = input("Enter your feedback: ")

    print("\nEvaluation Result")
    print(f"Human Rating: {rating}/5")
    print(f"Feedback: {feedback}")


# ============================================================
# 02. RULE-BASED EVALUATION
# Scenario: Check whether an answer about a tax deduction
# contains the required information and avoids unsupported claims.
# Evaluation: Predefined rules.
# ============================================================

def rule_based_evaluation():

    print("\n" + "=" * 60)
    print("02. RULE-BASED EVALUATION")
    print("=" * 60)

    taxpayer_query = (
        "I paid a premium for my life insurance policy. "
        "Can I claim a deduction for it?"
    )

    prompt = f"""
    You are an Income Tax Helpdesk assistant.

    Answer the taxpayer's question in 2-3 sentences.

    Explain that eligibility depends on the applicable tax regime
    and relevant statutory conditions.

    Do not assume that every insurance premium qualifies.
    Do not invent deduction limits.

    Taxpayer question:
    {taxpayer_query}
    """

    generated_answer = call_llm(prompt)

    print("\nTaxpayer Question:")
    print(taxpayer_query)

    print("\nAI Generated Answer:")
    print(generated_answer)

    # Define evaluation rules.
    rules = {
        "Mentions tax regime": any(
            term in generated_answer.lower()
            for term in ["tax regime", "old regime", "new regime"]
        ),
        "Mentions eligibility conditions": any(
            term in generated_answer.lower()
            for term in ["eligible", "eligibility", "conditions", "subject to"]
        ),
        "Avoids guaranteed deduction claims": not any(
            term in generated_answer.lower()
            for term in [
                "everyone can claim",
                "always deductible",
                "guaranteed deduction"
            ]
        )
    }

    print("\nRule-based Evaluation:")

    passed = 0

    for rule, result in rules.items():
        status = "PASS" if result else "FAIL"
        print(f"{rule}: {status}")

        if result:
            passed += 1

    print(f"\nRules Passed: {passed}/{len(rules)}")


# ============================================================
# 03. EXACT MATCH EVALUATION
# Scenario: Classify a taxpayer's helpdesk query.
# Evaluation: Compare predicted category with expected category.
# ============================================================

def exact_match_evaluation():

    print("\n" + "=" * 60)
    print("03. EXACT MATCH EVALUATION")
    print("=" * 60)

    taxpayer_query = (
        "I sold some shares this year and made a profit. "
        "How should I report this income in my tax return?"
    )

    categories = [
        "Refund",
        "Tax Deduction",
        "Capital Gains",
        "ITR Filing"
    ]

    prompt = f"""
    You are an Income Tax Helpdesk query classification system.

    Classify the taxpayer's query into exactly one of these categories:
    {", ".join(categories)}

    Return only the category name.
    Do not provide an explanation.

    Taxpayer query:
    {taxpayer_query}
    """

    predicted_category = call_llm(prompt).strip()

    # Expected category is the human-verified label.
    expected_category = "Capital Gains"

    print("\nTaxpayer Query:")
    print(taxpayer_query)

    print(f"\nExpected Category: {expected_category}")
    print(f"Predicted Category: {predicted_category}")

    # Exact match comparison.
    is_correct = (
        predicted_category.casefold() == expected_category.casefold()
    )

    print("\nEvaluation Result:")

    if is_correct:
        print("PASS - Exact Match")
    else:
        print("FAIL - No Exact Match")


# ============================================================
# 04. SIMILARITY EVALUATION
# Scenario: Taxpayer asks how freelance income is treated.
# Evaluation: TF-IDF and cosine similarity against a reference.
# ============================================================

def similarity_evaluation():

    print("\n" + "=" * 60)
    print("04. SIMILARITY EVALUATION")
    print("=" * 60)

    taxpayer_query = (
        "I work as a freelancer and receive payments from multiple "
        "clients. How should I report this income?"
    )

    prompt = f"""
    You are an Income Tax Helpdesk assistant.

    Answer the taxpayer's question in 2-3 sentences.
    Explain that the tax treatment depends on the nature of the
    freelance activity and applicable provisions.
    Mention that income and relevant expenses should be reported
    appropriately.
    Avoid giving unsupported tax rates or deduction limits.

    Taxpayer question:
    {taxpayer_query}
    """

    generated_answer = call_llm(prompt)

    # Illustrative reference answer for comparison.
    # Validate against official guidance before production use.
    reference_answer = (
        "Income earned from freelance work generally needs to be "
        "reported in the income tax return under the applicable "
        "income category, depending on the nature of the activity. "
        "Maintain records of income received and eligible business "
        "expenses, and determine the applicable tax treatment "
        "based on the relevant provisions."
    )

    print("\nTaxpayer Query:")
    print(taxpayer_query)

    print("\nAI Generated Answer:")
    print(generated_answer)

    print("\nReference Answer:")
    print(reference_answer)

    # Convert both answers into TF-IDF vectors.
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([
        generated_answer,
        reference_answer
    ])

    # Calculate cosine similarity.
    similarity_score = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    print("\nSimilarity Evaluation:")
    print(f"Cosine Similarity: {similarity_score:.2f}")

    if similarity_score >= 0.50:
        print("PASS - Sufficient lexical similarity")
    else:
        print("FAIL - Low lexical similarity")


# ============================================================
# 05. LLM-AS-A-JUDGE
# Scenario: Taxpayer asks why their tax calculation differs
# from their employer's estimate.
# Evaluation: Another LLM evaluates the generated answer.
# ============================================================

def llm_as_a_judge():

    print("\n" + "=" * 60)
    print("05. LLM-AS-A-JUDGE")
    print("=" * 60)

    taxpayer_query = (
        "My employer estimated my annual income tax, but my own "
        "calculation gives a different amount. Why could there "
        "be a difference?"
    )

    answer_prompt = f"""
    You are an Income Tax Helpdesk assistant.

    Answer the taxpayer's question in 2-3 sentences.
    Explain possible reasons for differences, such as assumptions
    about income, deductions, exemptions, tax regime, and timing
    of calculations.
    Do not assume which calculation is correct.

    Taxpayer question:
    {taxpayer_query}
    """

    generated_answer = call_llm(answer_prompt)

    # Illustrative reference answer for evaluation.
    # Validate against official guidance before production use.
    reference_answer = (
        "An employer's tax estimate may differ from your calculation "
        "because of differences in the income figures, deductions, "
        "exemptions, tax regime, or assumptions used. Compare the "
        "income and declarations considered in both calculations. "
        "If the difference remains unclear, review your tax details "
        "with a qualified tax professional."
    )

    print("\nTaxpayer Query:")
    print(taxpayer_query)

    print("\nAI Generated Answer:")
    print(generated_answer)

    print("\nLLM Judge Evaluation:")

    judge_prompt = f"""
    You are an independent evaluator assessing an
    Income Tax Helpdesk AI assistant.

    Evaluate the generated answer against the reference answer.

    Taxpayer Question:
    {taxpayer_query}

    Reference Answer:
    {reference_answer}

    Generated Answer:
    {generated_answer}

    Evaluate these criteria:
    1. Correctness: Does the answer avoid misleading tax information?
    2. Completeness: Does it cover the important points?
    3. Relevance: Does it answer the taxpayer's question?

    Give a score from 1 to 5.

    Return your evaluation in this format:

    Correctness: [score]/5
    Completeness: [score]/5
    Relevance: [score]/5
    Overall Score: [score]/5
    Verdict: [PASS or FAIL]
    Explanation: [Brief explanation]

    Do not reward unsupported tax claims.
    """

    judge_result = call_llm(judge_prompt)

    print(judge_result)


# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":

    print("~" * 60)
    print("PROMPT EVALUATION - INCOME TAX HELPDESK")
    print("~" * 60)

    manual_evaluation()

    rule_based_evaluation()

    exact_match_evaluation()

    similarity_evaluation()

    llm_as_a_judge()

    print("\n" + "~" * 60)
    print("PROMPT EVALUATION COMPLETED")
    print("~" * 60)
