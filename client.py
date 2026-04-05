"""
Example MCP client that connects to the FastMCP server and exercises
its tools, resources, and prompts.

Usage:
    1. Start the server with HTTP transport:
           python server.py  --transport http --port 8000
       (or: fastmcp run server.py:mcp --transport http --port 8000)

    2. In another terminal, run this client:
           python client.py
"""

import asyncio

from fastmcp import Client


async def main() -> None:
    client = Client("http://localhost:8000/mcp")

    async with client:
        # -- Tools ----------------------------------------------------------

        print("=== Tools ===")

        result = await client.call_tool("add", {"a": 3, "b": 7})
        print(f"add(3, 7) = {result}")

        result = await client.call_tool(
            "create_note",
            {"title": "Shopping List", "content": "Eggs, milk, bread, butter"},
        )
        print(f"create_note -> {result}")

        result = await client.call_tool(
            "create_note",
            {"title": "Meeting Notes", "content": "Discuss Q2 roadmap with the team"},
        )
        print(f"create_note -> {result}")

        result = await client.call_tool("list_notes", {})
        print(f"list_notes -> {result}")

        result = await client.call_tool("search_notes", {"query": "roadmap"})
        print(f"search_notes('roadmap') -> {result}")

        # -- Resources ------------------------------------------------------

        print("\n=== Resources ===")

        notes = await client.read_resource("notes://all")
        print(f"notes://all -> {notes}")

        note = await client.read_resource("notes://Meeting%20Notes")
        print(f"notes://Meeting Notes -> {note}")

        status = await client.read_resource("status://server")
        print(f"status://server -> {status}")

        # -- Prompts --------------------------------------------------------

        print("\n=== Prompts ===")

        prompt = await client.get_prompt("summarize_notes")
        print(f"summarize_notes -> {prompt}")

        prompt = await client.get_prompt("draft_note", {"topic": "Python decorators"})
        print(f"draft_note('Python decorators') -> {prompt}")


if __name__ == "__main__":
    asyncio.run(main())
