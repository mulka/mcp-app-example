import argparse

from prefab_ui.app import PrefabApp
from prefab_ui.components import Text
from fastmcp import FastMCP

mcp = FastMCP("Hello Prefab")


@mcp.tool(app=True)
def hello_prefab() -> PrefabApp:
    return PrefabApp(view=Text("Hello, world!"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Hello Prefab MCP server")
    parser.add_argument(
        "--transport",
        "-t",
        choices=("stdio", "http", "sse", "streamable-http"),
        default=None,
        help="Transport (default: stdio, or FASTMCP_* env / .env)",
    )
    parser.add_argument(
        "--host",
        default=None,
        help="Bind address for HTTP-based transports (default: FastMCP settings)",
    )
    parser.add_argument(
        "--port",
        "-p",
        type=int,
        default=None,
        help="Port for HTTP-based transports (default: FastMCP settings)",
    )
    args = parser.parse_args()
    kwargs = {}
    if args.transport is not None:
        kwargs["transport"] = args.transport
    if args.host is not None:
        kwargs["host"] = args.host
    if args.port is not None:
        kwargs["port"] = args.port
    mcp.run(**kwargs)


if __name__ == "__main__":
    main()
