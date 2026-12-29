"""
rag = Retrieval-Augmented Generation, built from scratch.
indexing done once
1 load documents
2 split them into chunks
3 embed each chunk
4 save chunks + vector index

asking every question
5. embed the question
6. find the most similar chunks retrival
7.put those chunks in the prompt augmentation
8 let the llm answer generation

 run me with : python rag.py
"""

import json
import math
import os
import sys
from pathlib import Path

from ollama import Client

#-------settings (can be changed with environment variables)------
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen2.5:1.5b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

PROJECT_FOLDER = Path(__file__).parent
DATA_FOLDER = PROJECT_FOLDER / "data"
INDEX_FILE = PROJECT_FOLDER / "index.json"

CHUNK_SIZE = 60   # words per chunk
OVERLAP = 15      # words shared between neighbouring chunks, so no idea is cut in half
TOP_K = 3         # how many chunks to give the LLM

client = Client(host=OLLAMA_HOST)

def log(message: str):
    # We print progress messages to "stderr" (the error/log channel) instead of the normal
    # output. Reason: our MCP server talks to its client over normal output (stdout),
    # and stray prints there would confuse it.
    print(message, file=sys.stderr)

#------1 load docs----
def load_documents()  -> list[dict]:
    documents = []
    for file in sorted(DATA_FOLDER.glob("*.txt")):
        text = file.read_text(encoding="utf-8")
        documents.append({"source": file.name, "text": text})
    log(f"loaded {len(documents)} documents from {DATA_FOLDER.name}/")
    return documents

#--------2 split into chunks-------
def split_into_chunks(text: str, chunk_size: int=CHUNK_SIZE, overlap: int = OVERLAP) -> list[str]:
    words = text.split()
    chunks = []
    step = chunk_size - overlap
    words = text.split()
    chunks = []
    step = chunk_size - overlap
    for start in range(0, len(words), step):
        chunk_words = words[start:start + chunk_size]
        chunks.append(" ".join(chunk_words))
        if start + chunk_size >= len(words):
            break
    return chunks

#----------3 embed ---------------
def embed(text: str) -> list[float]:
    response = client.embed(model=EMBED_MODEL, input=text)
    return response["embeddings"][0]


#--------------4 build and save the index (our tiny "vector database")---
def build_index() -> list[dict]:
    index = []
    for doc in load_documents():
        for number, chunk in enumerate(split_into_chunks(doc["text"])):
            index.append({
                "id": f"{doc['source']}#{number}",
                "source": doc["source"],
                "text": chunk,
                "vector": embed(chunk),
            })
    INDEX_FILE.write_text(json.dumps(index), encoding="utf-8")
    log(f"Saved {len(index)} chunks to {INDEX_FILE.name}")
    return index

def load_index() -> list[dict]:
    if not INDEX_FILE.exists():
        log("No index found, building it now...")
        return build_index()
    return json.loads(INDEX_FILE.read_text(encoding="utf-8"))

#------------5+6 retrival: find the chunks closest in meaning-----
def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x,y in zip(a,b))
    length_a = math.sqrt(sum(x * x for x in a))
    length_b = math.sqrt(sum(y * y for y in b))
    return dot / (length_a * length_b)

def search(question: str, top_k : int = TOP_K) -> list[dict]:
    index = load_index()
    question_vector = embed(question)
    scored = []
    for item in index:
        score = cosine_similarity(question_vector,item["vector"])
        scored.append({"id": item["id"], "source": item["source"],
                      "text": item["text"], "score": round(score,3)})
    scored.sort(key=lambda item: item["score"], reverse=True) #best first
    return scored[:top_k]

#-------------7+8 augmented the prompt and generate the answer-----
def answer(question: str) -> dict:
    results = search(question)
    context = "\n\n".join(f"[{r['source']}] {r['text']}" for r in results)

    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the cafe documents."

Context:
{context}

Question: {question}"""

    response = client.chat(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": "You are the helpful assistant of Sunrise Cafe."},
            {"role": "user", "content": prompt},
        ],
        options={"temperature": 0},   # facts, not creativity
    )
    return {
        "question": question,
        "answer": response["message"]["content"],
        "sources": [{"id": r["id"], "score": r["score"]} for r in results],
    }


if __name__ == "__main__":
    build_index()   # rebuild every time you run this file, so edits to data/ are picked up
    print("\nAsk about Sunrise Cafe (type 'quit' to stop).")
    print("Try: How much is masala chai? | Can I bring my dog? | What is the capital of France?\n")
    while True:
        question = input("Question: ")
        if question.strip().lower() == "quit":
            break
        print("\nTop matching chunks:")
        for r in search(question):
            print(f"  {r['score']}  {r['id']}: {r['text'][:70]}...")
        result = answer(question)
        print("\nAnswer:", result["answer"], "\n")
    