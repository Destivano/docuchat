import requests, chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
db = chromadb.PersistentClient(path="chroma_db")
collection = db.get_collection("docs")

def answer(question: str) -> str:
    hits = collection.query(query_embeddings=[model.encode(question).tolist()], n_results=5)
    context = "\n\n---\n\n".join(
        f"[{m['source']}]\n{d}"
        for d, m in zip(hits["documents"][0], hits["metadatas"][0])
    )
    prompt = f"""Answer the question using ONLY the context below.
Cite the source filename in brackets. If the answer isn't in the context, say so.

CONTEXT:
{context}

QUESTION: {question}"""
    r = requests.post("http://host.docker.internal:11434/api/chat", json={
        "model": "llama3.2:3b",
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
    })
    return r.json()["message"]["content"]

if __name__ == "__main__":
    while True:
        q = input("\nAsk: ")
        print(answer(q))