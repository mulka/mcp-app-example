"""Docker entrypoint: patches fastmcp dev apps to bind 0.0.0.0 for container use."""

import asyncio
import os
import sys

import uvicorn

import fastmcp.cli.apps_dev as apps_dev

# Patch the dev UI's uvicorn to listen on all interfaces.
_orig_config_init = uvicorn.Config.__init__


def _config_init_bind_all(self, app, *args, **kwargs):
    if kwargs.get("host") == "localhost":
        kwargs["host"] = "0.0.0.0"
    _orig_config_init(self, app, *args, **kwargs)


uvicorn.Config.__init__ = _config_init_bind_all  # type: ignore[method-assign]


# Patch the MCP subprocess to also listen on all interfaces.
async def _start_user_server(server_spec, mcp_port, *, reload=True):
    cmd = [
        sys.executable, "-m", "fastmcp.cli", "run", server_spec,
        "--transport", "http", "--host", "0.0.0.0",
        "--port", str(mcp_port), "--no-banner",
    ]
    cmd.append("--reload" if reload else "--no-reload")
    env = {**os.environ, "FASTMCP_LOG_LEVEL": "WARNING"}
    return await asyncio.create_subprocess_exec(
        *cmd, env=env, start_new_session=sys.platform != "win32",
    )


apps_dev._start_user_server = _start_user_server  # type: ignore[assignment]

asyncio.run(apps_dev.run_dev_apps("server.py", reload=False))
