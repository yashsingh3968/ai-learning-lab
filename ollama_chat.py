#step 1 with ai talk to a llm runnoing on your laptop via Ollama.
#run me with : python ollam_chat.py

import os

from ollama import Client

#where is ollama running ? on your laptop it is http://localhost:11434
OLLAMA_HOST= os.getenv("OLLAMA_HOST", "http://localhost:11434")
CHAT_MODEL= os.getenv("CHAT_MODEL", "qwen2.5:1.5b")

client = Client(host=OLLAMA_HOST)

#--------------1 one simple question ---------
""" a chat is a list of messages . each message has a role and some content .
system = instructions taht set the ai's behaviour 
user = what the human says
assistant = what the ai said back"""
response = client.chat(
    model=CHAT_MODEL,
    messages=[
        {"role": "system", "content": "you are a friendly teacher . answer in 2 short sentences ."},
        {"role": "user", "content": "what is a llm?"},
    ],
)
print("answer:", response["message"]["content"])

#-------------- 2 temperature : how creative random the answer is ----------
# 0 = focused and repeatable , 1+ = more creative and varied
for temperature in [0.0,1.2]:
    response = client.chat(
        model=CHAT_MODEL,
        messages=[{"role":"user", "content": "give me a name for a cafe. Only the name."}],
        options={"temperature": temperature},
    )
    print(f"temperature={temperature}:", response["message"]["content"])

#-------------3 streaming print words a they are generated ---------
print("\n Streaming answer : ", end="")
for chunk in client.chat(
    model=CHAT_MODEL,
    messages=[{"role": "user", "content": "Explain what a token is in one sentence."}],
    stream=True,
):
    print(chunk["message"]["content"], end="", flush=True)
print()

#-----4 a chatbot with memory-------
""" the model itself remember nothing between calls 
 memory = we send the whole conversationhistory every time"""
history = [{"role": "system", "content": "you are a helpful assistant. keep answer short."}]
print("\nchat with the model ! type 'quite' to stop.")
while True:
    user_text = input("you: ")
    if user_text.strip().lower() == "quit":
        break
    history.append({"role":"user","content": user_text})
    response = client.chat(model=CHAT_MODEL, messages=history)
    answer=response["message"]["content"]
    history.append({"role":"assistant", "contant" : answer})
    print("AI:", answer)