# A WEB API for our RAG assistant, built with FastAPI.
# Other programs (or you, in the browser) can now ask questions over HTTP.
#
# Run me with:  uvicorn app:app --reload
# Then open:    http://localhost:8000/docs   (an interactive test page made for you)

from fastapi import FastAPI
from pydantic import BaseModel

import rag

app= FastAPI(title="sunrise cafe assistant", version="1.0")

#pydabtic models describe the shapeof the json we accept and check it for us

class Question(BaseModel):
    question: str

@app.get("/") #get = "give me something"
def home():
    return{"status": "ok", "message": "sunrise cafe assistant is running. visit/docs"}

@app.get("/search")
def search(q: str, top_k: int = 3): # /search?q=wifi&top_k=2  (q and top_k are "query parameters")
    return rag.search(q, top_k)


@app.post("/ask")                   # POST = "here is some data, do something with it"
def ask(body: Question):
    return rag.answer(body.question)


@app.post("/reindex")
def reindex():
    index = rag.build_index()
    return {"chunks": len(index)}