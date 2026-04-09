from prefab_ui.app import PrefabApp
from prefab_ui.components import Text
from fastmcp import FastMCP

mcp = FastMCP("Hello Prefab")

@mcp.tool(app=True)
def hello_prefab() -> PrefabApp:
    return PrefabApp(view=Text("Hello, world!"))
