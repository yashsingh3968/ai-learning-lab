# An AI AGENT = an LLM that can decide to use TOOLS, in a loop, until it can answer.
# Here the tools come from our MCP server, and the "brain" is qwen2.5:1.5b in Ollama.
#
#   You ask  ->  LLM sees question + tool list  ->  LLM asks for a tool call
#            ->  we run the tool via MCP  ->  give the result back to the LLM  ->  final answer
#
# Run me with:  python mcp_agent.py

import asyncio
import os
import sys
from mcp import Client, StdioServerParameters
from ollama import Client as OllamaClient

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen2.5:1.5b") #this model supports tool calling 

SERVER = StdioServerParameters(command=sys.executable, args=["mcp_server.py"])
ollama = OllamaClient(host=OLLAMA_HOST)

def mcp_tool_to_ollama(tool) -> dict:
    """ translate an mcp tool dscription into the format ollama expects"""
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.input_schema, # a json schema describing the argument
        },
    }

async def ask_agent(mcp: Client, tools: list[dict], question: str) -> str:
    messages = [
        {"role": "system", "content": "You are the Sunrise Cafe assistant. "
        "Use the tools to find facts. Answer briefly."},
        {"role": "user", "content": question},
    ]

    for step in range(5):   # safety limit: at most 5 rounds of tool use
        response = ollama.chat(model=CHAT_MODEL, messages=messages, tools=tools)
        message = response["message"]
        messages.append(message)

        if not message.get("tool_calls"):        # no tool needed -> this is the final answer
            return message["content"]

        for call in message["tool_calls"]:
            name = call["function"]["name"]
            arguments = call["function"]["arguments"]
            print(f"   [agent] calling tool {name} with {arguments}")
            result = await mcp.call_tool(name, arguments)
            tool_output = result.content[0].text
            messages.append({"role": "tool", "tool_name": name, "content": tool_output})

    return "Sorry, I could not finish in 5 steps."

async def main():
    async with Client(SERVER) as mcp:
        mcp_tools = await mcp.list_tools()
        tools = [mcp_tool_to_ollama(t) for t in mcp_tools.tools]
        print("Agent ready with tools:", [t["function"]["name"] for t in tools])
        print("Try: How many stars do I get for Rs 450? | When do you close on Sunday? | What is 15 + 27?")
        print("Type 'quit' to stop.\n")

        while True:
            question = input("You: ")
            if question.strip().lower() == "quit":
                break
            print("Agent:", await ask_agent(mcp, tools, question), "\n")


asyncio.run(main())

