import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer
# load_dotenv()
# my_api_keys=os.getenv("GROQ_API_KEY")

model=SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a, b):
    dot_product = np.dot(a, b)

    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    similarity = dot_product / (norm_a * norm_b)

    return similarity
text="Machine learning is fun"
res=model.encode(text)
print(res.shape)
print(res)
t1="There are 24 paid leaves"
t2="there are 24 vacation leaves"
e1=model.encode(t1)
e2=model.encode(t2)
print(cosine_similarity(e1,e2))