# How LLMs Actually Work

A practical introduction to the internal architecture and working principles of Large Language Models (LLMs).

The objective is to understand what happens behind the scenes when a user sends a prompt to an LLM and receives a generated response.

## 1. What is a Large Language Model?

A **Large Language Model (LLM)** is a neural network trained on large amounts of text data to learn language patterns and relationships between tokens.

It can perform tasks such as:

- Answering questions.
- Generating text.
- Summarizing documents.
- Translating languages.
- Writing and explaining code.
- Following natural language instructions.

Most modern LLMs are based on the Transformer architecture.

Examples include GPT, Claude, Gemini, and Llama model families.

## 2. How Does an LLM Work? High-Level Overview

Consider the prompt:

> Explain Artificial Intelligence in simple words.

An LLM processes this prompt through several stages:

1. **Input:** Receives the user's prompt.
2. **Tokenization:** Converts the text into tokens.
3. **Embedding:** Converts token IDs into numerical vector representations.
4. **Positional Information:** Incorporates information about token positions.
5. **Transformer Processing:** Processes token representations through attention and neural network layers.
6. **Prediction:** Calculates probabilities for possible next tokens.
7. **Decoding:** Selects the next token according to the generation strategy.
8. **Iteration:** Repeats the process until a stopping condition is reached.
9. **Output:** Converts generated tokens back into readable text.

This is a simplified view of a typical autoregressive Transformer-based LLM.

## 3. Tokens and Tokenization

### What is a Token?

A **token** is a unit of text processed by a language model.

A token may represent:

- A complete word.
- Part of a word.
- Punctuation.
- Whitespace or another text fragment.

For example, the sentence:

`Generative AI is powerful.`

Might be divided into tokens representing `Generative`, ` AI`, ` is`, ` powerful`, and `.`.

The exact tokenization depends on the tokenizer.

### What is Tokenization?

**Tokenization** is the process of converting text into a sequence of tokens that a model can process.

Each token is mapped to a numerical token ID from the model's vocabulary.

A simplified illustration:

```text
Input:
"Hello World"

Tokens:
["Hello", " World"]

Token IDs:
[15496, 1917]
```

These IDs are illustrative; actual IDs depend on the tokenizer.

### Why Does Tokenization Matter?

- Models process tokens rather than raw text.
- Token counts affect context-window usage.
- API usage and pricing are often based on tokens.
- Different languages and text formats can produce different token counts.

## 4. Embeddings and Vector Representations

### What is an Embedding?

An **embedding** is a numerical vector representation of an item, such as a token, word, sentence, or document.

In an LLM, token IDs are mapped to learned embedding vectors.

These vectors allow the neural network to process information mathematically.

### Example

```text
Token: "King"

Embedding:
[0.21, 0.45, -0.18, 0.72, ...]

Token: "Queen"

Embedding:
[0.19, 0.48, -0.12, 0.69, ...]
```

Actual embeddings contain many dimensions.

### Why Are Embeddings Important?

- Represent tokens numerically.
- Provide input to Transformer layers.
- Allow models to learn useful relationships between tokens.
- Form the basis for contextual representations as information flows through the network.

**Important:** An LLM's internal token embeddings are not the same thing as sentence embeddings commonly used in semantic search and RAG systems.

## 5. Understanding Transformer Architecture

### What is a Transformer?

The **Transformer** is a neural network architecture introduced in the 2017 research paper _Attention Is All You Need_.

It uses attention mechanisms to process relationships between tokens and has become the foundation of most modern LLMs.

### Main Transformer Architectures

| Architecture    | Description                                                                        | Examples         |
| --------------- | ---------------------------------------------------------------------------------- | ---------------- |
| Encoder-only    | Processes input representations for tasks such as understanding and classification | BERT             |
| Decoder-only    | Generates output autoregressively, one token at a time                             | GPT-style models |
| Encoder-decoder | Encodes input and generates output using a decoder                                 | T5               |

Many modern conversational LLMs use decoder-only Transformer architectures.

### Main Components

A typical Transformer block includes:

1. **Self-Attention:** Allows tokens to incorporate information from other relevant tokens.
2. **Feed-Forward Network:** Applies additional learned transformations to token representations.
3. **Residual Connections:** Help information and gradients flow through deep networks.
4. **Layer Normalization:** Helps stabilize the network's computations.

Multiple Transformer blocks are stacked to form the model.

## 6. Attention Mechanism

### What is Attention?

**Attention** is a mechanism that allows a model to determine how much information from other tokens should influence the representation of a particular token.

Consider:

> The developer placed the laptop on the desk because it was heavy.

Understanding what "it" refers to requires considering the surrounding context.

Attention helps the model learn relationships between tokens.

### Query, Key, and Value (Q, K, V)

Self-attention uses three learned projections:

- **Query (Q):** Represents what a token is looking for.
- **Key (K):** Represents information used to determine how relevant a token is.
- **Value (V):** Represents the information that can be passed to other tokens.

The attention calculation is commonly expressed as:

\[
Attention(Q,K,V) =
softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

Where:

- \(Q\) represents queries.
- \(K\) represents keys.
- \(V\) represents values.
- \(d_k\) is the key vector dimension.

The result is a weighted combination of value vectors.

### What is Multi-Head Attention?

Multi-Head Attention runs multiple attention operations in parallel.

Each head can learn different relationships between tokens. Their results are combined to create a richer representation.

### What is Causal Attention?

In decoder-only language models, causal attention prevents a token from accessing future tokens during autoregressive generation.

For example, when predicting the next token in:

`The sky is`

The model can use the preceding context, but not tokens that have not yet been generated.

## 7. Positional Encoding

### Why Does a Transformer Need Positional Information?

Attention alone does not inherently tell the model the order in which tokens appeared.

Consider:

- The dog chased the cat.
- The cat chased the dog.

The same words appear, but their order changes the meaning.

Transformers therefore incorporate positional information into token representations.

### Common Approaches

- **Sinusoidal Positional Encoding:** Uses mathematical sine and cosine functions to represent positions.
- **Learned Positional Embeddings:** Learns position representations during training.
- **Rotary Position Embeddings (RoPE):** Incorporates positional information through rotations applied to query and key representations.

Different Transformer architectures use different positional strategies.

## 8. How Are LLMs Trained?

LLM training generally involves several stages.

### 8.1 Data Collection and Preparation

Large datasets are collected from sources such as text, code, and other permitted training data.

The data is cleaned, filtered, deduplicated, and converted into a format suitable for training.

### 8.2 Pre-training

During pre-training, the model learns general language patterns from large amounts of data.

Many decoder-only LLMs use an objective called **next-token prediction**.

Given a sequence of tokens, the model learns to predict the next token.

For example:

```text
Input:
"Artificial Intelligence is"

Expected next token:
"powerful"
```

The model adjusts its parameters to improve its predictions.

### 8.3 Loss Function

A loss function measures how different the model's predictions are from the expected target.

For next-token prediction, cross-entropy loss is commonly used.

The training process aims to minimize this loss across training examples.

### 8.4 Backpropagation and Gradient Descent

- **Forward Pass:** The model produces predictions.
- **Loss Calculation:** The prediction error is calculated.
- **Backpropagation:** Gradients are calculated to determine how model parameters contributed to the error.
- **Optimizer:** Updates model parameters to reduce future errors.

This process is repeated across many training examples.

### 8.5 Fine-Tuning and Alignment

After pre-training, models may undergo additional training to improve their behaviour for particular tasks.

Examples include:

- Supervised Fine-Tuning (SFT).
- Instruction Tuning.
- Preference Optimization.
- Reinforcement Learning from Human Feedback (RLHF).

These techniques can improve instruction following, response quality, and alignment with desired behaviour.

## 9. Next-Token Prediction

### What is Next-Token Prediction?

Next-token prediction is the process of estimating the probability of each possible next token given the tokens that came before it.

For example:

```text
Input:
"Python is a"

Possible next tokens:
"programming"  → 0.65
"language"     → 0.20
"popular"      → 0.10
"computer"     → 0.05
```

The probabilities above are illustrative.

The model produces scores called **logits**. A softmax function can convert these scores into a probability distribution.

### How Does the Model Generate Text?

1. The model receives the input token sequence.
2. It processes the sequence through its Transformer layers.
3. It produces logits for the next token.
4. A decoding strategy selects a token.
5. The selected token is added to the sequence.
6. The model repeats the process.

This is called **autoregressive generation**.

## 10. Inference and Text Generation

### What is Inference?

**Inference** is the process of using a trained model to generate predictions or outputs for new inputs.

When a user sends a prompt to an LLM, the model performs inference rather than training.

### Common Decoding Strategies

**Greedy Decoding**

Selects the token with the highest probability at each step.

- Predictable output.
- Can produce repetitive or less diverse responses.

**Temperature**

Temperature controls how sharply or evenly the model's token probabilities are distributed during sampling.

- Lower temperature generally makes output more predictable.
- Higher temperature generally allows more varied output.

**Top-K Sampling**

Restricts token selection to the K most likely candidates.

**Top-P Sampling**

Restricts token selection to the smallest set of tokens whose cumulative probability reaches a specified threshold.

These strategies influence the diversity and predictability of generated text.

## 11. Context Window

### What is a Context Window?

A **context window** is the maximum amount of tokenized information a model can consider in a single processing context.

It may include:

- System instructions.
- Conversation history.
- User prompts.
- Retrieved documents.
- Other context provided to the model.
- Space reserved for generated output.

### Why Does It Matter?

- Limits how much information can be processed at once.
- Affects how much conversation history can be included.
- Influences token consumption and cost.
- Requires context management for long conversations and large documents.

A context window should not be confused with long-term memory. The model does not automatically retain every conversation after the context is no longer provided.

## 12. Putting It All Together

The following is a simplified view of how a decoder-only LLM generates a response.

```text
User Prompt
     |
     v
Tokenization
     |
     v
Token IDs
     |
     v
Token Embeddings
     |
     v
Positional Information
     |
     v
Transformer Layers
     |
     +--> Self-Attention
     |
     +--> Feed-Forward Network
     |
     v
Logits
     |
     v
Sampling / Decoding
     |
     v
Next Token
     |
     +------> Repeat Generation
     |
     v
Generated Tokens
     |
     v
Detokenization
     |
     v
Final Response
```

## 13. Key Takeaways

- LLMs are neural networks trained on large amounts of data.
- Tokenization converts text into tokens and numerical token IDs.
- Embeddings convert token IDs into vector representations.
- Transformers use attention mechanisms to process token relationships.
- Positional information helps models account for token order.
- Pre-training teaches models general patterns through objectives such as next-token prediction.
- Inference uses the trained model to generate output.
- Autoregressive models generate text one token at a time.
- Temperature and sampling strategies influence generated responses.
- Context windows limit the amount of information available to the model in a processing context.

---

**Understand the architecture. Explore the mathematics. Discover how LLMs work.**
