import asyncio
import os

from pydantic import AnyUrl

from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client

# Create server parameters for stdio connection
server_params = StdioServerParameters(
    command="python",
    args=["main.py"],
)


async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()

            # List available tools
            tools = await session.list_tools()
            print(f"Available tools: {[t.name for t in tools.tools]}")

            # Call the encode tool
            encode_result = await session.call_tool("encode", arguments={"text": "hello world"})
            if encode_result.structuredContent:
                encoded_tokens = encode_result.structuredContent.get("result")
                print(f"Encode result: {encoded_tokens}")

                # Call the decode tool
                decode_result = await session.call_tool("decode", arguments={"tokens": encoded_tokens})
                if decode_result.structuredContent:
                    decoded_text = decode_result.structuredContent.get("result")
                    print(f"Decode result: {decoded_text}")


def main():
    """Entry point for the client script."""
    asyncio.run(run())


if __name__ == "__main__":
    main()
