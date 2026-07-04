import json
import requests

def ask(prompt: str, context: str = "") -> str:
    messages = [
        {"role": "system", "content": "You are a concise assistant."},
    ]
    if context:
        messages.append({
            "role": "system",
            "content": f"Use the following context to answer the user's question:\n\n{context}",
        })
    messages.append({"role": "user", "content": prompt})

    r = requests.post("http://localhost:11434/api/chat", json={
        "model": "llama3.2:3b",
        "messages": messages,
        "stream": True,
    }, stream=True)

    full_reply = ""
    for line in r.iter_lines():
        if not line:
            continue
        chunk = json.loads(line)
        full_reply += chunk["message"]["content"]
        if chunk.get("done"):
            break
    return full_reply

context = (
    "DocuChat is a small project that lets you chat with an LLM running "
    "locally through Ollama, using the /api/chat endpoint."
)
print(ask("What is DocuChat and how does it talk to the model?", context=context))