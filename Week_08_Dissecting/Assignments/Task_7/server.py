from mcp.server.mcpserver import MCPServer

mcp = MCPServer("course-tools")

@mcp.tool()
def count_lines(path: str) -> int:
    """Count the lines in a text file."""
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)

if __name__ == "__main__":
    mcp.run(transport="stdio")