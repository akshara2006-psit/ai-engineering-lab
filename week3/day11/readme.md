# Day 11 – Introduction to Retrieval-Augmented Generation (RAG)

## Overview

This project introduces Retrieval-Augmented Generation (RAG), a technique that combines information retrieval with Large Language Model (LLM) generation.

The application retrieves relevant information from a custom knowledge base based on the user's question and passes the retrieved information to an LLM through a prompt. The LLM then generates an answer using the provided context.

This project demonstrates a basic RAG workflow using Python, Groq API, and a manually created knowledge base.

## Concepts Covered

- Retrieval-Augmented Generation (RAG)
- Knowledge Base
- Information Retrieval
- Context Injection
- LLM-Based Answer Generation
- Prompt Engineering
- Hallucination Reduction
- API Integration with Groq
- Python Functions and Dictionaries

## Tech Stack

- Python
- Groq API
- `openai/gpt-oss-120b`
- `python-dotenv`

## How RAG Works

RAG combines two processes:

1. **Retrieval:** Retrieve relevant information from an external knowledge source based on the user's query.
2. **Generation:** Provide the retrieved information to an LLM so it can generate an answer grounded in the available context.

Instead of relying entirely on the information learned during training, the model receives relevant information at inference time.

## Project Workflow

1. The user submits a question.
2. The `retrieve_info()` function searches the custom knowledge base using simple keyword-based conditions.
3. Relevant information is returned as context.
4. The context is inserted into the system prompt.
5. The question and context are sent to the Groq API.
6. The LLM generates a response based on the provided context.

## Knowledge Base

The project uses a Python dictionary to store custom information:

- Age
- Net worth

The retrieval function identifies relevant information by checking whether the user's question contains keywords such as `age` or `net worth`.

## Implementation

### `retrieve_info(question)`

This function retrieves relevant information from the knowledge base using simple keyword matching.

### `ask_llm(question)`

This function:

- Retrieves context using `retrieve_info()`.
- Creates a system prompt containing the retrieved context.
- Sends the context and user question to the Groq API.
- Returns the generated response.

## Example

**Question:**

What is the age of the student?

**Retrieved Context:**

The age of Akshara is 20.

**LLM Response:**

The model generates an answer based on the retrieved context.

## Learning Outcomes

- Understood the basic architecture of RAG.
- Learned how retrieval and generation work together.
- Implemented a basic retrieval mechanism using Python.
- Learned how to inject retrieved context into an LLM prompt.
- Understood how external knowledge can supplement an LLM's existing knowledge.
- Explored how providing relevant context can help reduce hallucinations.

## Future Improvements

- Replace keyword-based retrieval with semantic search.
- Store information in a vector database.
- Generate embeddings for knowledge base documents.
- Retrieve multiple relevant documents.
- Implement similarity-based retrieval.
- Add structured output validation.
- Handle missing context more explicitly.
- Build a document-based RAG pipeline using PDFs.