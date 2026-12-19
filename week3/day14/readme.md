# Day 14 – Building RAG with Qdrant Vector Database

## Overview

On Day 14 of my AI Engineering learning journey, I implemented a Retrieval-Augmented Generation (RAG) pipeline using **Qdrant Cloud as a vector database**.

In this implementation, documents are loaded from a text file, converted into numerical embeddings using Sentence Transformers, and stored in Qdrant. When a user asks a question, the system converts the query into an embedding, retrieves the most relevant documents using vector similarity search, and passes the retrieved context to a Groq LLM to generate an answer.

This project builds upon the semantic search implementation from Day 13 by introducing persistent vector storage and database-powered retrieval.

## Concepts Learned

- Vector Databases
- Qdrant Cloud
- Collections and Points
- Vector Embeddings
- Payload and Metadata
- Cosine Similarity
- Vector Similarity Search
- Upsert Operations
- Top-K Retrieval
- Retrieval-Augmented Generation (RAG)
- Context-Grounded LLM Responses

## Tech Stack

- **Python** – Main programming language
- **Qdrant Cloud** – Vector database
- **Qdrant Client** – Python client for interacting with Qdrant
- **Sentence Transformers** – Text embedding generation
- **all-MiniLM-L6-v2** – 384-dimensional embedding model
- **Groq API** – LLM inference
- **python-dotenv** – Environment variable management

## How the System Works

The application follows these steps:

1. **Environment Setup:** Load Qdrant URL, Qdrant API key, and Groq API key from environment variables.
2. **Connect to Qdrant:** Establish a connection with Qdrant Cloud.
3. **Create Collection:** Create a collection named `knowledge` with a vector size of 384 and cosine distance.
4. **Load Documents:** Read multiple text documents from `knowledge.txt`.
5. **Generate Embeddings:** Convert each document into a 384-dimensional vector using `all-MiniLM-L6-v2`.
6. **Create Qdrant Points:** Associate each vector with a unique ID and its original text as payload.
7. **Upload Documents:** Use Qdrant's `upsert()` operation to insert or update the points.
8. **Search Documents:** Convert the user query into an embedding and retrieve the top 3 most similar documents from Qdrant.
9. **Prepare Context:** Extract the original text from the retrieved payloads.
10. **Generate Answer:** Pass the question and retrieved context to the Groq LLM to generate the final response.

## Understanding Qdrant Components

### 1. Collection

A collection is a group of points stored in Qdrant.

The implementation creates a collection named `knowledge` with:
- Vector size: 384
- Distance metric: Cosine

### 2. Point

A point is an individual record in Qdrant consisting of:

- **ID:** Unique identifier of the record.
- **Vector:** Numerical representation of the document.
- **Payload:** Additional information associated with the vector, such as the original document text.

### 3. Payload

Payload stores the original document text alongside its vector.

This allows the application to retrieve meaningful text after finding similar vectors.

### 4. Upsert

The `upsert()` operation inserts a new point or updates an existing point if the same ID already exists.

### 5. Vector Similarity Search

Qdrant compares the query embedding with stored document embeddings using cosine similarity and returns the most relevant matches.

## RAG Pipeline

```text
          knowledge.txt
                |
                v
        Load Documents
                |
                v
       Sentence Transformer
                |
                v
       Document Embeddings
                |
                v
          Create Points
                |
                v
           Qdrant Cloud
                |
                |
       ---------------------
                |
          User Question
                |
                v
          Query Embedding
                |
                v
       Qdrant Similarity Search
                |
                v
       Retrieve Top 3 Documents
                |
                v
        Extract Payload Text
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

## Example

**User Query:**

How many vacation days do I get?

**Retrieved Context:**

Employees receive 24 days of paid leave per year.

**Expected Answer:**

You receive 24 days of paid leave per year.

## Important Learning

- A vector database stores and retrieves numerical embeddings based on similarity.
- Qdrant collections organize related vector records.
- Each Qdrant point contains an ID, vector, and optional payload.
- Payload helps preserve the original text and metadata associated with embeddings.
- `upsert()` supports both insertion and updating of records.
- Top-K retrieval returns multiple relevant documents instead of only the best match.
- Separating retrieval from generation makes RAG applications easier to understand and develop.
- Providing retrieved context can reduce hallucinations, but does not guarantee completely accurate answers.

## Day 13 vs Day 14

| Feature | Day 13 | Day 14 |
|---|---|---|
| Knowledge storage | Python list | Qdrant Cloud |
| Embedding model | all-MiniLM-L6-v2 | all-MiniLM-L6-v2 |
| Vector storage | NumPy array | Qdrant |
| Similarity search | Manual cosine similarity | Qdrant search |
| Retrieval | Top-1 | Top-3 |
| Original document storage | Python list | Qdrant payload |
| LLM | Groq | Groq |

## Current Implementation Scope

This implementation includes:
- Reading documents from a text file.
- Generating embeddings locally.
- Creating a Qdrant collection.
- Storing vectors and document text as payload.
- Performing top-3 similarity search.
- Generating context-based responses using Groq.

The current implementation recreates the collection when executed, so existing collection data is deleted and uploaded again. It does not yet include advanced chunking, hybrid search, reranking, or metadata filtering.

## Future Improvements

- Implement document chunking for large documents.
- Add metadata filtering.
- Introduce similarity thresholds.
- Separate document ingestion from query-time retrieval.
- Avoid recreating the collection on every execution.
- Support PDF and DOCX document ingestion.
- Explore hybrid search combining keyword and semantic retrieval.
- Implement reranking for improved retrieval quality.
- Add source citations to generated answers.
- Build a document-based question-answering application.

## Learning Outcome

Day 14 helped me understand how a vector database fits into a practical RAG architecture.

I learned how to connect Python with Qdrant Cloud, create collections, store embeddings with payloads, perform similarity searches, and integrate retrieved information with an LLM.

This was an important step toward building scalable, document-based AI applications.