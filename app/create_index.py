import pandas as pd
import faiss
import pickle

from sentence_transformers import SentenceTransformer

print("Loading dataset...")

df = pd.read_csv("data/python_qa_dataset.csv")


df = df.head(1000)

documents = []

for _, row in df.iterrows():
    text = f"""
    Title: {row['Title']}

    Question:
    {row['Body_question']}

    Answer:
    {row['Body_answer']}
    """

    documents.append(text)

print(f"Total documents loaded: {len(documents)}")

print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

print("Creating embeddings...")
embeddings = model.encode(
    documents,
    show_progress_bar=True
)

dimension = embeddings.shape[1]

print("Creating FAISS index...")
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, "data/faiss_index.bin")

with open("data/documents.pkl", "wb") as file:
    pickle.dump(documents, file)

print("Index created successfully!")