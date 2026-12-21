# Define Generative AI

An introduction to **Artificial Intelligence (AI), Machine Learning (ML), Deep Learning (DL) and Generative AI (GenAI)**.

This module explores the evolution of AI, explains how Generative AI works, introduces different generative model categories and highlights their real-world applications.

## Learning Objectives

By the end of this module, you will understand:

- What Artificial Intelligence is.
- The relationship between AI, Machine Learning and Deep Learning.
- What Generative AI is and how it differs from traditional predictive AI.
- How Generative AI models learn and generate content.
- Different categories of Generative AI models.
- The difference between LLMs and other generative models.
- Real-world applications of Generative AI.
- Capabilities, limitations and challenges of Generative AI.

## 1. What is Artificial Intelligence?

**Artificial Intelligence (AI)** is a field of computer science focused on building systems that can perform tasks that typically require human intelligence.

These tasks include learning, reasoning, problem-solving, understanding language, recognizing images and making decisions.

### Examples

- Navigation applications finding the fastest route.
- Email applications identifying spam.
- Recommendation systems suggesting movies.
- Voice assistants understanding spoken commands.
- Chatbots answering questions.

AI systems can use predefined rules, statistical techniques, machine learning models or a combination of these approaches.

## 2. What is Machine Learning?

**Machine Learning (ML)** is a subset of Artificial Intelligence that enables computers to learn patterns from data and make predictions or decisions without being explicitly programmed with rules for every possible situation.

Instead of manually defining every rule, developers provide data and a learning algorithm that identifies patterns.

### Example: Email Spam Detection

1. Collect thousands of emails labelled as spam or legitimate.
2. Extract useful information from the emails.
3. Train a machine learning model using this data.
4. The model learns patterns associated with spam.
5. When a new email arrives, the model predicts whether it is spam.

### Types of Machine Learning

| Type                   | Definition                                    | Example               |
| ---------------------- | --------------------------------------------- | --------------------- |
| Supervised Learning    | Learns from labelled data                     | Spam detection        |
| Unsupervised Learning  | Finds patterns in unlabelled data             | Customer segmentation |
| Reinforcement Learning | Learns through actions, rewards and penalties | Game-playing agents   |

## 3. What is Deep Learning?

**Deep Learning (DL)** is a subset of Machine Learning that uses artificial neural networks with multiple layers to learn complex patterns from data.

These networks are loosely inspired by the structure of the human brain, although their actual operation is based on mathematical computations.

Deep Learning is particularly useful when working with large amounts of complex data, such as images, audio, video and text.

### How Does Deep Learning Work?

A neural network generally consists of:

- **Input Layer:** Receives the input data.
- **Hidden Layers:** Process information and learn patterns.
- **Output Layer:** Produces a prediction or result.

During training, the network adjusts its parameters to reduce the difference between its predictions and the expected results.

### Examples

- Facial recognition.
- Speech recognition.
- Medical image analysis.
- Object detection in autonomous vehicles.
- Language understanding.

## 4. What is Generative AI?

**Generative Artificial Intelligence (Generative AI or GenAI)** is a category of AI that uses models trained on data to generate new content, such as text, images, audio, video and code.

Unlike systems that primarily classify or predict outcomes, Generative AI models learn patterns and relationships in their training data and use those learned patterns to produce new outputs.

### Traditional AI vs Generative AI

Consider an application that receives a photograph of an animal.

**Traditional AI:**

The model analyzes the photograph and predicts that the animal is a dog.

Output: `Dog`

**Generative AI:**

The model receives a text prompt:

"Write a short story about a dog exploring a forest."

It generates a new story based on the prompt.

Output: A newly generated story.

The important distinction is that one application classifies existing input, while the other generates new content.

## 5. How Does Generative AI Work?

At a high level, Generative AI works through the following process:

1. **Data Collection:** The model is trained using large datasets, depending on its intended purpose.
2. **Preprocessing:** The training data is converted into a format suitable for the model.
3. **Model Training:** The model learns patterns, relationships and representations from the training data.
4. **Prompt or Input:** A user provides instructions, text, an image or another supported input.
5. **Generation:** The trained model uses its learned parameters and input context to generate an output.
6. **Output:** The generated content is returned to the user.

The exact process differs across model architectures. For example, an LLM generates text differently from an image-generation model.

## 6. Types of Generative AI Models

Generative AI includes several model categories.

### 6.1 Large Language Models (LLMs)

LLMs are models trained on large amounts of text to understand and generate language.

They can generate text, summarize documents, answer questions, translate languages and generate code.

Examples:

- GPT
- Claude
- Gemini
- Llama

### 6.2 Image Generation Models

These models generate or modify images based on text prompts or other image inputs.

Examples:

- DALL·E
- Stable Diffusion
- Midjourney

### 6.3 Audio and Speech Generation Models

These models can generate speech, music, sound effects or transform audio.

Examples:

- Text-to-Speech models.
- Music generation models.
- Voice generation models.

### 6.4 Video Generation Models

These models generate or transform video content using text, images or video inputs.

Examples:

- Sora
- Veo

### 6.5 Multimodal Models

Multimodal models can process or generate information across multiple modalities, such as text, images, audio and video.

For example, a multimodal assistant might receive an image and a question about it, then generate a text response.

## 7. Generative AI vs Traditional AI

Traditional AI and Generative AI are not mutually exclusive categories. Generative AI is part of the broader AI landscape.

| Aspect            | Traditional Predictive AI                 | Generative AI                                        |
| ----------------- | ----------------------------------------- | ---------------------------------------------------- |
| Primary purpose   | Predict, classify or make decisions       | Generate new content                                 |
| Typical input     | Structured or unstructured data           | Prompts and other supported inputs                   |
| Typical output    | Labels, scores and predictions            | Text, images, audio, video and code                  |
| Example           | Predicting customer churn                 | Generating a customer support response               |
| Common techniques | Classification, regression and clustering | Transformers, diffusion models and generative models |

**Important:** Generative AI can also perform classification and prediction tasks. The distinction describes the primary objective of the application, not an absolute technical boundary.

## 8. Real-World Applications of Generative AI

| Industry             | Application                                                    |
| -------------------- | -------------------------------------------------------------- |
| Software Development | Code generation, debugging and documentation                   |
| Healthcare           | Clinical documentation support and medical research assistance |
| Banking              | Customer support and document processing                       |
| Education            | Personalized learning content and tutoring                     |
| Marketing            | Content creation and campaign ideas                            |
| Customer Service     | Conversational assistants                                      |
| Media                | Image, audio and video generation                              |
| Enterprise           | Knowledge assistants and workflow automation                   |

## 9. Capabilities and Limitations

### Capabilities

- Generates content in multiple formats.
- Understands and responds to natural language instructions.
- Summarizes and transforms information.
- Assists with reasoning and problem-solving tasks.
- Supports software development and automation.
- Enables natural language interaction with enterprise systems.

### Limitations

- **Hallucinations:** Can generate convincing but incorrect information.
- **Bias:** Can reproduce biases present in training data.
- **Knowledge Limitations:** May not know recent events without access to updated information.
- **Context Limitations:** Can only process information within its supported context limits.
- **Privacy Risks:** Sensitive information must be handled carefully.
- **Reliability:** Generated outputs require validation, particularly in critical applications.

## 10. Key Takeaways

- Artificial Intelligence is the broader field of building intelligent systems.
- Machine Learning enables systems to learn patterns from data.
- Deep Learning uses multilayer neural networks to learn complex representations.
- Generative AI focuses on generating new content.
- Large Language Models are one category of Generative AI models.
- Generative AI has applications across industries, but its outputs are not automatically accurate or reliable.

---

**Understand the evolution of AI. Discover the power of Generative AI.**
