# 📚 Study Assistant – Prompt Engineering Playground

## Overview

Study Assistant is an interactive AI-powered learning application built using **Streamlit** and **Ollama**. The project demonstrates various **Prompt Engineering techniques** by allowing users to compare how different prompting strategies influence the quality and structure of Large Language Model (LLM) responses.

Instead of relying on cloud-based APIs, the application runs locally using **Gemma 3** through Ollama, making it cost-effective and suitable for experimentation and learning.

---

## Objectives

* Understand Prompt Engineering concepts.
* Explore how LLM responses change with different prompting techniques.
* Learn how local LLM inference works using Ollama.
* Build an end-to-end Generative AI application using Streamlit.

---

## Concepts Applied

### 1. Large Language Models (LLMs)

The application uses a Transformer-based Large Language Model (Gemma 3) running locally through Ollama.

Key concepts:

* Tokenization
* Embeddings
* Self-Attention
* Transformer Blocks
* Language Modeling Head
* Autoregressive Token Generation

---

### 2. Prompt Engineering Techniques

The project implements multiple prompting strategies:

#### Zero-Shot Prompting

The model receives only the task description without examples.

Example:

```text
Explain Binary Search.
```

---

#### Role Prompting

The model is assigned a specific role before generating the response.

Example:

```text
You are an expert computer science teacher.
Explain Binary Search to an intermediate student.
```

---

#### Few-Shot Prompting

The model is provided with examples before the actual query.

Example:

```text
Topic: Loop
Explanation: Repeats instructions.

Topic: Function
Explanation: Reusable block of code.

Topic: Binary Search
Explanation:
```

---

#### Chain of Thought (CoT) Prompting

The model is encouraged to reason step-by-step.

Example:

```text
Explain Binary Search.

Think step by step:
1. Definition
2. Working
3. Example
4. Complexity
```

---

#### Structured Output Prompting

The model is instructed to return information in JSON format.

Example:

```json
{
  "topic": "",
  "definition": "",
  "example": "",
  "applications": []
}
```

---

### 3. Local LLM Inference with Ollama

The application communicates with Ollama through its REST API.

Workflow:

```text
User Input
    ↓
Prompt Generation
    ↓
Ollama API
    ↓
Gemma 3 Model
    ↓
LLM Response
    ↓
Streamlit UI
```

---

## Features

### Topic-Based Learning

Users can enter any topic and generate AI explanations.

Examples:

* Binary Search
* Recursion
* Operating Systems
* Machine Learning

---

### Difficulty Selection

Users can choose:

* Beginner
* Intermediate
* Advanced

This affects the generated prompt and response complexity.

---

### Single Technique Mode

Generate responses using a selected Prompt Engineering technique.

---

### Compare All Techniques Mode

Generate responses from all prompting strategies simultaneously and compare their outputs.

Techniques compared:

* Zero Shot
* Role Prompting
* Few Shot
* Chain of Thought
* Structured Output

![alt text](image-1.png)

---

### Prompt Visualization

Displays the exact prompt sent to the LLM.

This helps users understand how prompt design affects model behavior.
![alt text](image.png)

---

### Structured JSON Rendering

When Structured Output mode is selected, JSON responses are automatically formatted and displayed using Streamlit's JSON viewer.

---

### Response Generation Status

Interactive feedback using:

* Generating...
* Response Generated

Improves user experience during model inference.

---

### Response Time Tracking

Displays the total time taken by the model to generate a response.

Example:

```text
Response generated in 1023.15 seconds
```
![alt text](image-2.png)

---

## Tech Stack

### Frontend

* Streamlit

### LLM Runtime

* Ollama

### Model

* Gemma 3

### Backend Communication

* Python Requests Library

---

## Project Structure

```text
StudyAssistant/

│
├── app.py
├── llm.py
├── prompts.py
├── requirements.txt
├── README.md
│
└── venv/
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd StudyAssistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama.

Pull the Gemma model:

```bash
ollama pull gemma3:4b
```

Run the model:

```bash
ollama run gemma3:4b
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Learning Outcomes

By completing this project, the following concepts were explored:

* Prompt Engineering
* Zero-Shot Learning
* Few-Shot Learning
* Chain-of-Thought Prompting
* Structured Output Generation
* Local LLM Deployment
* Ollama Integration
* Streamlit Application Development
* REST API Communication
* LLM Response Analysis

---

## Future Enhancements

* Streaming responses token-by-token
* Chat history support
* Conversation memory
* PDF-based question answering
* Retrieval Augmented Generation (RAG)
* Multi-model comparison
* Prompt template library
* Export responses as PDF

---