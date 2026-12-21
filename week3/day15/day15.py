from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct,
    Filter,
    FieldCondition,
    MatchValue,
    PayloadSchemaType
)
from sentence_transformers import SentenceTransformer

# 1. Connect to Qdrant
client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

COLLECTION = "multi_tenant_demo"

# 2. Create collection
if client.collection_exists(COLLECTION):
    client.delete_collection(COLLECTION)

client.create_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(
        size=384,
        distance=Distance.COSINE
    )
)

# 3. Create embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 4. Documents belonging to different companies
documents = [
    ("Company_A", "Employees receive 24 days of paid leave."),
    ("Company_A", "Employees receive 3000 rupees gym allowance."),
    ("Company_B", "Employees receive 30 days of paid leave."),
    ("Company_B", "Employees receive 5000 rupees gym allowance.")
]

# 5. Generate embeddings and upload
points = []

for i, (tenant, text) in enumerate(documents):

    embedding = model.encode(text).tolist()

    points.append(
        PointStruct(
            id=i + 1,
            vector=embedding,
            payload={
                "text": text,
                "tenant_id": tenant
            }
        )
    )

client.upsert(
    collection_name=COLLECTION,
    points=points
)

# 6. Create payload index
client.create_payload_index(
    collection_name=COLLECTION,
    field_name="tenant_id",
    field_schema=PayloadSchemaType.KEYWORD
)

# 7. Search with tenant filtering
def search(query, tenant_id):

    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=COLLECTION,
        query=query_vector,
        query_filter=Filter(
            must=[
                FieldCondition(
                    key="tenant_id",
                    match=MatchValue(value=tenant_id)
                )
            ]
        ),
        limit=2,
        with_payload=True
    ).points

    for result in results:
        print(result.payload["text"])
        print("Score:", round(result.score, 3))


# 8. Test both companies
print("\nCompany A results:")
search("How many vacation days?", "Company_A")

print("\nCompany B results:")
search("How many vacation days?", "Company_B")