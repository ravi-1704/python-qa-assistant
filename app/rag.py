import faiss
import pickle

from sentence_transformers import SentenceTransformer

print("Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Loading FAISS index...")

index = faiss.read_index("data/faiss_index.bin")

with open("data/documents.pkl", "rb") as file:
    documents = pickle.load(file)

def get_answer(question):

    question_embedding = model.encode([question])

    distances, indices = index.search(question_embedding, 3)

    results = []

    for idx in indices[0]:
        results.append(documents[idx])

    return "\n\n".join(results)