"""
Example MCP server built with FastMCP.

Demonstrates tools, resources, resource templates, and prompts
for a simple note-taking and utility service.
"""

import json
from datetime import datetime, timezone

from fastmcp import FastMCP

mcp = FastMCP(
    name="Example Notes Server",
    instructions=(
        "A simple note-taking server with utility tools. "
        "Use the notes resource to read stored notes, "
        "the tools to create notes or perform calculations, "
        "and the prompts to generate summaries."
    ),
)

# ---------------------------------------------------------------------------
# In-memory notes store
# ---------------------------------------------------------------------------

_notes: dict[str, dict] = {}


# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------


@mcp.tool
def add(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b


@mcp.tool
def create_note(title: str, content: str) -> dict:
    """Create a new note with a title and content. Returns the saved note."""
    note = {
        "title": title,
        "content": content,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _notes[title] = note
    return note


@mcp.tool
def list_notes() -> list[str]:
    """Return the titles of all stored notes."""
    return list(_notes.keys())


@mcp.tool
def search_notes(query: str) -> list[dict]:
    """Search notes by keyword in title or content."""
    query_lower = query.lower()
    return [
        note
        for note in _notes.values()
        if query_lower in note["title"].lower()
        or query_lower in note["content"].lower()
    ]


# ---------------------------------------------------------------------------
# Resources
# ---------------------------------------------------------------------------


@mcp.resource("notes://all")
def get_all_notes() -> str:
    """Return every stored note keyed by title."""
    return json.dumps(_notes, indent=2)


@mcp.resource("notes://{title}")
def get_note_by_title(title: str) -> str:
    """Return a single note by its title."""
    if title in _notes:
        return json.dumps(_notes[title], indent=2)
    return f"Note '{title}' not found."


@mcp.resource("status://server")
def server_status() -> str:
    """Return basic server health information."""
    return json.dumps(
        {
            "status": "ok",
            "note_count": len(_notes),
            "server_time": datetime.now(timezone.utc).isoformat(),
        },
        indent=2,
    )


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------


@mcp.prompt
def summarize_notes() -> str:
    """Generate a prompt that asks the LLM to summarize all stored notes."""
    if not _notes:
        return "There are no notes stored yet. Please create some notes first."

    notes_text = "\n\n".join(
        f"### {note['title']}\n{note['content']}" for note in _notes.values()
    )
    return (
        "Please provide a concise summary of the following notes:\n\n"
        f"{notes_text}"
    )


@mcp.prompt
def draft_note(topic: str) -> str:
    """Generate a prompt that asks the LLM to draft a note on a given topic."""
    return (
        f"Please draft a short, informative note about: {topic}\n\n"
        "The note should have a clear title and well-structured content."
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run()
