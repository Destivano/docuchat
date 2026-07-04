from fastapi import FastAPI
from pydantic import BaseModel
from rag import answer

app = FastAPI(title="DocuChat")

class Question(BaseModel):
    text: str

@app.post("/chat")
def chat(q: Question):
    return {"answer": answer(q.text)}