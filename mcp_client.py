# An MCP CLIENT: it starts our MCP server, asks what it offers, and uses it.
# No AI here yet, just us calling the tools ourselves, to see how MCP works.
# Run me with:  python mcp_client.py

import asyncio
import sys
from mcp import Client,StdioServerParameters

# How to start the server: "python mcp_server.py"
# sys.executable = the exact Python you are using (the one inside your venv)

SERVER = StdioServerParameters(command=sys.executable, args=["mcp_server.py"])

async def main():
    async with Client(SERVER) as client:   # starts the server and connects ("handshake")

        #1 discover: what tools does the server have ?
        tools = await client.list_tools()
        print("tools offered the server:")
        for tool in tools.tools:
            print(f"-{ tool.name}: {tool.description.splitlines()[0]}")
            print(f" arguments: {tool.input_schema['properties']}")

        #2 call tools with arguments
        result = await client.call_tool("add", {"a": 7, "b": 5})
        print("\nadd(7,5) =", result.content[0].text)

        result = await client.call_tool("stars_for_amount", {"amount_spent": 450})
        print("stars_for_amount(450) =", result.content[0].text)

        result = await client.call_tool("search_cafe_docs", {"question": "are pets allowed?"})
        print("\nsearch_cafe_docs('are pets allowed') returned:\n", result.content[0].text[:300],"...")

        #3 read resourse
        resource = await client.read_resource("cafe://menu")
        print("\nfirst line of resource cafe://menu:", resource.contents[0].text.splitlines()[0])

        #4 get a prompt template
        prompt = await client.get_prompt("cafe_helper", {"question": "do you have vegan food?"})
        print("\nprompt 'cafe_helper' gives:", prompt.messages[0].content.text)

asyncio.run(main)