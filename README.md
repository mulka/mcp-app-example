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

### 4. Run with Docker

The image uses Python **3.12.11** (same as `.tool-versions`), installs
dependencies from `requirements.txt`, and runs `fastmcp dev apps` — the same
dev UI from step 3, with the MCP server on port 8000 and the dev UI on port
8080.

**Build.** FastMCP is installed from the public GitHub repo over HTTPS (no authentication required):

```bash
docker build -t mcp-app-example .
```

**Run.** Map both the dev UI (8080) and MCP server (8000):

```bash
docker run --rm -p 8080:8080 -p 8000:8000 mcp-app-example
```

Open `http://localhost:8080` in your browser for the dev UI, or point an MCP
client at `http://localhost:8000/mcp`.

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
