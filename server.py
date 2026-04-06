"""
Example MCP server built with FastMCP.

Demonstrates tools, resources, resource templates, prompts,
and a Prefab UI form for a simple note-taking service.
"""

import json
from datetime import datetime, timezone

from pydantic import BaseModel, Field
from fastmcp import FastMCP
from fastmcp.apps.form import FormInput


class NoteForm(BaseModel):
    """Schema for creating or updating a note via the Prefab UI form."""

    title: str = Field(description="Note title")
    content: str = Field(
        description="Note body",
        json_schema_extra={"ui": {"type": "textarea"}},
    )
    archived: bool = Field(default=False, description="Mark note as archived")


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
def create_note(title: str, content: str, archived: bool = False) -> dict:
    """Create a new note with a title, content, and optional archived flag. Returns the saved note."""
    note = {
        "title": title,
        "content": content,
        "archived": archived,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _notes[title] = note
    return note


@mcp.tool
def archive_note(title: str) -> dict | str:
    """Archive a note by title. Sets the archived flag to True."""
    if title not in _notes:
        return f"Note '{title}' not found."
    _notes[title]["archived"] = True
    return _notes[title]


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
# Prefab UI Form
# ---------------------------------------------------------------------------


def _handle_note_form(note_form: NoteForm) -> str:
    """Process a submitted NoteForm and upsert the note in the store."""
    note = {
        "title": note_form.title,
        "content": note_form.content,
        "archived": note_form.archived,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _notes[note_form.title] = note
    status = "archived" if note_form.archived else "active"
    return f"Note '{note_form.title}' saved ({status})."


mcp.add_provider(
    FormInput(
        model=NoteForm,
        title="Create / Edit Note",
        tool_name="note_form",
        submit_text="Save Note",
        on_submit=_handle_note_form,
    )
)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run()
