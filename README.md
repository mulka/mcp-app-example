# FastMCP Example App

A simple [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) server
built with [FastMCP](https://gofastmcp.com/). It implements a lightweight
note-taking service that demonstrates the four core MCP building blocks:

| Capability          | What it does in this app                           |
|---------------------|----------------------------------------------------|
| **Tools**           | `add`, `create_note`, `list_notes`, `search_notes` |
| **Resources**       | `notes://all`, `status://server`                   |
| **Resource templates** | `notes://{title}` (dynamic lookup by title)     |
| **Prompts**         | `summarize_notes`, `draft_note`                    |

## Quickstart

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the server

**stdio transport** (default, used by Claude Desktop and other local clients):

```bash
python server.py
```

**HTTP transport** (useful for remote access or testing with the example client):

```bash
python server.py --transport http --port 8000
```

You can also use the FastMCP CLI:

```bash
fastmcp run server.py:mcp --transport http --port 8000
```

### 3. Try the example client

With the server running on HTTP (step 2), open a second terminal:

```bash
python client.py
```

This will call every tool, read every resource, and fetch every prompt,
printing the results to the console.

## Project structure

```
.
├── server.py          # MCP server — tools, resources, prompts
├── client.py          # Example client that exercises the server
├── requirements.txt   # Python dependencies
└── README.md
```

## Connecting to Claude Desktop

Add the following to your Claude Desktop MCP configuration
(`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "example-notes": {
      "command": "python",
      "args": ["server.py"]
    }
  }
}
```

## License

This example is provided as-is for educational purposes.
