"""
Example MCP client: invokes the hello_prefab app tool over HTTP.

Usage:
    1. Start the server with HTTP transport:
           python3 server.py --transport http --port 8000

    2. Run this client:
           python3 client.py
"""

import asyncio

from fastmcp import Client


async def main() -> None:
    client = Client("http://localhost:8000/mcp")

    async with client:
        result = await client.call_tool(
            "hello_prefab",
            {},
        )
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
