# Day 13 – Semantic Search and RAG Using Multiple Documents

## Overview

On Day 13 of my AI Engineering learning journey, I implemented a basic **Semantic Search and Retrieval-Augmented Generation (RAG)** system using multiple text documents.

The system converts documents and user queries into numerical embeddings, compares them using cosine similarity, retrieves the most relevant document, and passes that document as context to an LLM for answer generation.

This implementation demonstrates how semantic search can retrieve information based on meaning rather than relying only on exact keyword matching.

## Concepts Learned

- Text Embeddings
- Sentence Transformers
- Semantic Search
- Cosine Similarity
- Document Embeddings
- Query Embeddings
- Information Retrieval
- Retrieval-Augmented Generation (RAG)
- Context Injection into LLMs
- Top-1 Document Retrieval

## Tech Stack

- **Python** – Main programming language
- **Sentence Transformers** – Generating text embeddings
- **all-MiniLM-L6-v2** – Embedding model
- **NumPy** – Numerical operations and cosine similarity
- **Groq API** – LLM inference
- **python-dotenv** – Environment variable management

## How the System Works

The implementation follows these steps:

1. **Create a Knowledge Base:** Store multiple text documents containing information about employee policies.
2. **Generate Document Embeddings:** Convert each document into a 384-dimensional numerical vector using `all-MiniLM-L6-v2`.
3. **Generate Query Embedding:** Convert the user's question into an embedding using the same model.
4. **Calculate Cosine Similarity:** Compare the query embedding with every document embedding.
5. **Retrieve the Most Relevant Document:** Sort similarity scores in descending order and select the document with the highest score.
6. **Pass Context to the LLM:** Send the original retrieved document and user question to the Groq API.
7. **Generate an Answer:** The LLM generates a response based on the retrieved context.

## Understanding the Main Components

### 1. Knowledge Base

A Python list containing multiple employee-policy documents:

- Paid leave information
- Work-from-office policy
- Gym reimbursement
- Home internet reimbursement
- Notice period

### 2. Document Embeddings

```python
document_embeddings = model.encode(documents)
```

This converts all documents into numerical vectors.

Since the embedding model generates 384-dimensional vectors, five documents produce an embedding matrix of shape:

`(5, 384)`

Document embeddings are generated once and reused for subsequent queries.

### 3. Cosine Similarity

Cosine similarity measures how similar two vectors are based on their direction.

Formula:

`similarity = (A · B) / (||A|| × ||B||)`

A higher similarity score generally indicates greater semantic similarity.

### 4. Semantic Retrieval

The `retrieve()` function:

- Iterates through document embeddings.
- Calculates similarity between the query and each document.
- Stores similarity scores with their original documents.
- Sorts the results in descending order.
- Returns the most relevant document.

The current implementation retrieves the **top-1 document**.

### 5. LLM Response Generation

The `ask_llm()` function sends two messages to the Groq API:

- System message containing the retrieved context and response instructions.
- User message containing the original question.

The LLM uses this context to generate an answer.

## Example

**User Query:**

How much vacation do I get?

**Retrieved Document:**

Employees receive 24 days of paid leave per year.

**Expected Answer:**

You receive 24 days of paid leave per year.

## RAG Workflow

```text
        Knowledge Base
               |
               v
      Multiple Documents
               |
               v
       Document Embeddings
               |
               |
User Query --> Query Embedding
               |
               v
       Cosine Similarity
               |
               v
      Retrieve Top Document
               |
               v
       Retrieved Context
               |
               v
          Groq LLM
               |
               v
        Final Answer
```

## Important Learning

- Embeddings represent the semantic meaning of text as numerical vectors.
- Semantic search retrieves information based on meaning and contextual similarity.
- Cosine similarity helps compare query and document embeddings.
- Document embeddings can be precomputed instead of regenerated for every query.
- RAG combines retrieval with LLM-based generation.
- Providing relevant context can help reduce hallucinations, but does not guarantee completely accurate answers.

## Current Implementation Scope

This project implements basic semantic search and RAG using an in-memory Python list and NumPy.

It currently uses:
- A local Sentence Transformer embedding model.
- Precomputed document embeddings.
- Cosine similarity for retrieval.
- Top-1 document retrieval.
- Groq API for answer generation.

It does not yet implement a vector database, FAISS, persistent document storage, or advanced retrieval techniques.

## Future Improvements

- Implement Top-K document retrieval.
- Add a similarity threshold to handle irrelevant queries.
- Introduce FAISS for efficient similarity search over larger datasets.
- Implement document chunking for longer documents.
- Support PDF and DOCX document ingestion.
- Explore hybrid search combining keyword and semantic retrieval.
- Add reranking to improve retrieval relevance.
- Implement source citations in generated answers.
- Evaluate retrieval quality and answer accuracy.

## Learning Outcome

Day 13 helped me understand how embeddings, cosine similarity, semantic search, and LLMs work together to build a basic RAG pipeline.

This was an important step toward building document-based AI applications that can retrieve relevant information from multiple sources and generate context-aware responses.