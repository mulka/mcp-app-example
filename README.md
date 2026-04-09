# FastMCP Example App

A minimal [Model Context Protocol](https://modelcontextprotocol.io/) (MCP) server
built with [FastMCP](https://gofastmcp.com/) and [Prefab UI](https://github.com/PrefectHQ/prefab-ui).
It exposes one **app tool** that returns a tiny Prefab UI surface:

| Capability | What it does in this app |
|------------|---------------------------|
| **Tools**  | `hello_prefab` — returns a `PrefabApp` with a simple `Text("Hello, world!")` view |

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

**HTTP transport** (useful for remote access or HTTP-based clients):

```bash
python server.py --transport http --port 8000
```

You can also use the FastMCP CLI (equivalent for many setups):

```bash
fastmcp run server.py --transport http --port 8000
```

### 3. Preview the Prefab UI in the dev UI

```bash
fastmcp dev apps server.py
```

The dev UI opens at `http://localhost:8080`. Open the **`hello_prefab`** tool to see the sample UI.

## Project structure

```
.
├── server.py          # MCP server — `hello_prefab` app tool
├── client.py          # example MCP client over HTTP
├── requirements.txt   # Python dependencies
├── Dockerfile         # Optional container image for the server
└── README.md
```

## Connecting to Claude Desktop

Add something like the following to your Claude Desktop MCP configuration
(`claude_desktop_config.json`). Use the path to your Python interpreter and
set `cwd` to this project directory (or use absolute paths in `args`).

```json
{
  "mcpServers": {
    "hello-prefab": {
      "command": "python",
      "args": ["server.py"]
    }
  }
}
```

## License

This example is provided as-is for educational purposes.
