import tiktoken
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("tiktoken")

@mcp.tool()
def encode(text: str, encoding_name: str = "cl100k_base") -> list[int]:
    """Encodes a string into a list of tokens."""
    encoding = tiktoken.get_encoding(encoding_name)
    return encoding.encode(text)

@mcp.tool()
def decode(tokens: list[int], encoding_name: str = "cl100k_base") -> str:
    """Decodes a list of tokens into a string."""
    encoding = tiktoken.get_encoding(encoding_name)
    return encoding.decode(tokens)

if __name__ == "__main__":
    mcp.run()
