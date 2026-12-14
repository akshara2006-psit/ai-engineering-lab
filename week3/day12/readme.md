# Day 12 – Text Embeddings and Cosine Similarity

## Overview

On Day 12 of my AI Engineering learning journey, I explored **Text Embeddings and Cosine Similarity**, two important concepts used in Semantic Search and Retrieval-Augmented Generation (RAG).

I learned how to convert text into numerical vectors using Sentence Transformers and how to compare two sentences based on their semantic similarity using cosine similarity.

## Concepts Learned

### 1. Text Embeddings

Text embeddings are numerical representations of text that capture semantic and contextual information.

An embedding model converts a sentence into a vector containing numerical values.

For example:

- Input: `"Machine learning is fun"`
- Output: A numerical vector of 384 dimensions.

### 2. Sentence Transformers

Used the `SentenceTransformer` library to generate text embeddings.

Model used: `all-MiniLM-L6-v2`

Key points:
- Pretrained sentence embedding model.
- Produces 384-dimensional embeddings.
- Useful for semantic similarity and semantic search.
- Converts sentences into numerical vector representations.

### 3. Generating Embeddings

Used the `model.encode()` method to convert text into embeddings.

```python
text = "Machine learning is fun"

res = model.encode(text)

print(res.shape)
print(res)
```

The output shape is `(384,)`, representing a 384-dimensional vector.

### 4. Cosine Similarity

Cosine similarity measures the similarity between two vectors by calculating the cosine of the angle between them.

It is commonly used to compare text embeddings.

Formula:

\[
\text{Cosine Similarity}(A,B)=
\frac{A\cdot B}{\|A\|\times\|B\|}
\]

Interpretation:

- `1`: Same direction.
- Close to `1`: Highly similar.
- `0`: Perpendicular vectors.
- Close to `-1`: Opposite directions.

### 5. NumPy for Vector Operations

Used NumPy to perform mathematical operations:

- `np.dot(a, b)` – Calculates the dot product.
- `np.linalg.norm(a)` – Calculates the magnitude of a vector.
- `np.linalg.norm(b)` – Calculates the magnitude of another vector.

## Implementation

The implementation includes:

1. Loading the pretrained Sentence Transformer model.
2. Converting text into numerical embeddings.
3. Checking the dimensions of generated embeddings.
4. Generating embeddings for two sentences.
5. Calculating cosine similarity between the sentence embeddings.

Example sentences:

```python
t1 = "There are 24 paid leaves"
t2 = "there are 24 vacation leaves"
```

Although the sentences use different words, they communicate similar information.

Cosine similarity helps compare their semantic representations.

## Technologies Used

- Python
- NumPy
- Sentence Transformers
- all-MiniLM-L6-v2

## Key Learnings

- Understanding text embeddings and their importance in AI applications.
- Converting sentences into numerical vectors.
- Understanding embedding dimensions.
- Generating embeddings using Sentence Transformers.
- Understanding cosine similarity and its mathematical formula.
- Performing vector operations using NumPy.
- Understanding the difference between keyword-based search and semantic search.
- Learning how embeddings support semantic retrieval in RAG systems.

## Connection to RAG

Text embeddings are an important building block of Retrieval-Augmented Generation.

In semantic RAG systems:

1. Documents are converted into embeddings.
2. Embeddings are stored for retrieval.
3. User queries are also converted into embeddings.
4. Similarity search identifies relevant documents.
5. Retrieved information is passed to an LLM to generate an answer.

This learning provides the foundation for implementing semantic search in future projects.

## Future Improvements

- Implement semantic search over multiple sentences.
- Explore vector databases such as FAISS and ChromaDB.
- Learn document chunking and embedding storage.
- Build a semantic retrieval system.
- Integrate embeddings into a complete RAG application.

---

**Day 12 Completed – AI Engineering Learning Journey**

*Learning embeddings today, building smarter retrieval systems tomorrow!*