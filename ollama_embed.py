#step 2 with AI:embeddings, meaning turned into numbers.
#run me with : python ollama_embed.py

import math
import os

from ollama import Client

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

client = Client(host=OLLAMA_HOST)

def embed(text: str) -> list[float]:
    """turn text into a vector (a long list of numbers) that capturesits meaning."""
    response = client.embed(model=EMBED_MODEL, input=text)
    return response["embeddings"][0]

def cosine_similarity(a: list[float], b:list[float]) ->float:
    """How similar are two vectors? 1.0 = same direction (same meaning), near 0 = unrelated."""
    dot = sum(x*y for x ,y in zip(a,b))
    length_a =math.sqrt(sum(x *x for x in a))
    length_b =math.sqrt(sum(x *x for x in b))
    return dot / (length_a * length_b)

vector = embed("i love masala chai")
print("an embedding is a list of", len(vector), "numbers.first 5: ", vector[:5])

#Compare one question with several sentences
question = "what hot drinks do u have?"
sentences = [
    " we serve tea and cofee.",
    "our cafe opens at 7 in the morning.",
    "Dogs are allowed outside.",
    "hot chocolate is made with belgaian chocolate.",

]

question_vector = embed(question)
print(f"\n Question ; {question}")
for sentence in sentences:
    score = cosine_similarity(question_vector, embed(sentence))
    print(f" {score:.3f} {sentence}")
print("\nHigher score = closer in meaning. Notice no words need to match exactly!")