#lesson 6 modules , environment variables and async (you'll need all three later)
# Run me with:  python python_basics/06_modules_async.py

import asyncio
import os
import random
from datetime import datetime

# using modules from the standard library 
print ("now: ", datetime.now().strftime("%Y-%m-%d %H:%M"))
print("random dice roll;", random.randint(1,6))

#environment variables : settings that lives OUTSIDE your code 
# we use these to tell out app where ollama is , without editing the code
#os.getenv(name, default ) returns the default if the variables is not set
model = os.getenv("CHAT_MODEL", "qwen2.5:1.5b")
print("model to use :", model)

""" try it : windows powershell : $env:CHAT_MODEL="mistral"; python python_basics/06_modules_async.py"""

# ---------- async / await: doing work while waiting ----------
# Some code spends time WAITING (for a network reply, a model answer...).
# "async def" makes a function that can pause at "await" and let other work run.
# The MCP library is async, so you need to recognise this pattern.

async def makedish(name: str, seconds: float) -> str:
    print(f"started{name}")
    await asyncio.sleep(seconds)     #pretend we r waiting for something
    print(f" finished {name}")
    return name

async def main():
    #gather() runs severa waits at the same time 
    results = await asyncio.gather(
        makedish("rice", 2),
        makedish("dal", 1),
        makedish("chai", 0.5),

    )
    print("All ready:", results)
#asyncio.run() starts the async world from normal code
asyncio.run(main()) #takes about 2 secounds in total, not 3.5!

#--------__name__=="__main__"----------
#code under this line runs only when you run THIS file directly
#not when another file imports it . You'll see it in rag .py.
if __name__== "__main__":
    print("this file was run directly.")