# Day 15 – Multi-Tenant RAG with Qdrant

## Overview

Today, I learned how to implement **multi-tenant vector retrieval** using Qdrant, along with the fundamentals of **metadata filtering** and **HNSW indexing**.

The main objective was to understand how a single RAG system can store information from multiple companies while ensuring that each company retrieves only its own data.

## Concepts Learned

### 1. Multi-Tenant Architecture

Multi-tenancy allows multiple organizations or companies to use the same application while keeping their data logically isolated.

For example:

- Company A has its own HR policies.
- Company B has different HR policies.
- Both companies use the same RAG application.
- Each company should retrieve only its own information.

### 2. Metadata Filtering

Metadata is additional information stored alongside a vector.

In this program, each Qdrant point contains:

- `text`: The actual document content.
- `tenant_id`: The company to which the document belongs.

Example:

```python
payload = {
    "text": "Employees receive 24 paid leaves.",
    "tenant_id": "Company_A"
}
```

During retrieval, Qdrant applies a filter using the `tenant_id` field.

This ensures that the search results belong to the requested tenant.

### 3. Qdrant Payload Index

A payload index helps Qdrant efficiently filter points using metadata fields.

Example:

```python
client.create_payload_index(
    collection_name=COLLECTION_NAME,
    field_name="tenant_id",
    field_schema=PayloadSchemaType.KEYWORD
)
```

### 4. HNSW (Hierarchical Navigable Small World)

HNSW is a graph-based Approximate Nearest Neighbor (ANN) search algorithm.

It helps search large vector collections efficiently without comparing the query against every vector.

Important parameters:

- `m`: Controls the number of graph connections.
- `ef_construct`: Controls candidate exploration during index construction.
- `hnsw_ef`: Controls candidate exploration during search.

### 5. Metadata Filtering vs HNSW

| HNSW | Metadata Filtering |
|---|---|
| Helps find similar vectors efficiently | Restricts results using metadata |
| Uses a graph-based ANN index | Uses payload conditions |
| Focuses on vector search performance | Focuses on filtering relevant records |

Both can work together in a vector retrieval system.

## Practical Implementation

The mini-project demonstrates:

1. Connecting to Qdrant Cloud.
2. Creating a vector collection.
3. Generating document embeddings using `all-MiniLM-L6-v2`.
4. Storing vectors with document text and tenant metadata.
5. Creating a payload index for `tenant_id`.
6. Searching documents using tenant-specific filters.
7. Comparing retrieval results for Company A and Company B.

## Technologies Used

- Python
- Qdrant Cloud
- Qdrant Python Client
- Sentence Transformers
- `all-MiniLM-L6-v2`
- NumPy (for numerical operations, where needed)

## Key Learning Outcomes

- Understood multi-tenant RAG architecture.
- Learned how to attach metadata to Qdrant points.
- Implemented tenant-specific retrieval using metadata filters.
- Understood the purpose of payload indexes.
- Learned the fundamentals of HNSW and its important parameters.
- Understood the difference between vector indexing and metadata indexing.

## Important Security Consideration

In a production application, the backend should derive the `tenant_id` from the authenticated user's session or identity.

The application should never blindly trust a tenant ID supplied by the client. Every retrieval request must enforce the correct tenant boundary.

## What's Next?

Continue exploring:

- Advanced Qdrant filtering.
- HNSW configuration and performance tuning.
- Hybrid search (dense + sparse retrieval).
- Multi-tenant RAG with an LLM response-generation stage.
- Production-level access control and data isolation.

**Day 15 completed – Continuing my AI Engineering learning journey!**