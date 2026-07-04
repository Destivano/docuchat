from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")   # downloads once, runs on your GPU
v = model.encode("machine learning is fun")
print(len(v))    # 384 numbers — this is a "meaning fingerprint" of the sentence
