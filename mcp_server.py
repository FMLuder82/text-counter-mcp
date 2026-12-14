
from fastmcp import FastMCP
from text_counter import count_text

mcp = FastMCP("Text Counter")


@mcp.tool
def count_text_tool(text: str) -> dict:
    """
    Считает количество символов, слов и строк
    в переданном тексте.
    """
    return count_text(text)


if __name__ == "__main__":
    mcp.run(
    transport="http",
    host="127.0.0.1",
    port=8000
)
