import os
from pypdf import PdfReader
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
db = chromadb.PersistentClient(path="chroma_db")
collection = db.get_or_create_collection("docs")

def chunk(text, size=1200, overlap=150):
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i+size])
        i += size - overlap
    return chunks

for fname in os.listdir("data"):
    if not fname.endswith(".pdf"):
        continue
    reader = PdfReader(f"data/{fname}")
    text = " ".join(page.extract_text() or "" for page in reader.pages)
    pieces = chunk(text)
    collection.add(
        documents=pieces,
        embeddings=model.encode(pieces).tolist(),
        ids=[f"{fname}-{i}" for i in range(len(pieces))],
        metadatas=[{"source": fname}] * len(pieces),
    )
    print(f"ingested {fname}: {len(pieces)} chunks")