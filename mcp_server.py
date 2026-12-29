"""An MCP SERVER: it offers "tools", "resources" and "prompts" that any MCP client
(our own client, an AI agent, Claude Desktop, VS Code...) can discover and use.
Run me through the client:  python mcp_client.py
(A stdio MCP server is started BY the client, so running it alone just waits silently.)"""

import sys
from mcp.server.mcpserver import MCPServer
import rag #resuse the rag code we already wrote
server = MCPServer("sunrise-cafe", log_level="WARNING") # WARNING = show only problems, not every request

# ---------TOOLS: functions the AI can call ------
# The function name, the docstring and the type hints are sent to the AI,
# so it knows WHAT the tool does and WHAT arguments to give. Write them clearly!

@server.tool()
def add(a: int, b: int) -> int:
    """Add two whole numbers and return the result."""
    return a + b

@server.tool()
def starts_for_amount(amount_spent: float) -> int:
    """Calculate how many Sunrise Stars loyalty stars a customer earns for an amount in rupees."""
    return int(amount_spent // 100) #1 star for every rs 100

@server.tool()
def server_cafe_docs(question: str) -> str:
    """Search the Sunrise Cafe documents (menu, hours, policies, loyalty program)
    and return the most relevant text. Use this for any question about the cafe."""
    results = rag.search(question)
    return "\n\n".join(f"[{r['source']}] {r['text']}" for r in results)

# ----resource read only data , addressed by a URI (like a web address)------
@server.resource("cafe://menu")
def menu() -> str:
    """The full Sunrise Cafe menu."""
    return (rag.DATA_FOLDER / "menu.txt").read_text(encoding="utf-8")

#prompt resuable propmpt templates--
@server.prompt()
def cafe_helper(question: str) -> str:
    """A ready-made prompt for answering a customer question politely."""
    return f"you r a polite sunrise cafe waiter .use the search_cafe_docs tool, the answer: {question}"

if __name__== "__main__":
    # "stdio" = talk through standard input/output (the client starts us as a sub-process).
    # Run "python mcp_server.py http" to serve over HTTP at http://localhost:8001/mcp instead.
    if len(sys.argv) > 1 and sys.argv[1] == "http":
        server.run(transport="streamable-http", host="0.0.0.0", port=8001)
    else:
        server.run()
        