import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

index = faiss.read_index(
    "career_index.faiss"
)

with open(
    "chunks.pkl",
    "rb"
) as f:

    chunks = pickle.load(f)

def retrieve(query):

    query_embedding = model.encode(
        [query]
    )

    query_embedding = np.array(
        query_embedding,
        dtype="float32"
    )

    distances, indices = index.search(
        query_embedding,
        5
    )

    context = ""

    for idx in indices[0]:

        context += chunks[idx]
        context += "\n\n"

    return context