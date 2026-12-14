rom mcp.server.fastmcp import FastMCP

mcp = FastMCP("koyo-mcp-demo")

@mcp.tool()
def hello(name: str) -> str:
    """A simple demo tool to return greeting message"""
    return f"Hello, {name}! This is Koyo0630's MCP demo server."

if __name__ == "__main__":
    mcp.run()
