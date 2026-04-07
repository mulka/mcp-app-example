"""
Example MCP server built with FastMCP.

Exposes a Prefab UI form for creating and editing notes.
"""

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
        "Use the note_form tool when the user should fill out a note "
        "(title, content, optional archived). After calling it, wait for submission."
    ),
)

_notes: dict[str, dict] = {}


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


if __name__ == "__main__":
    mcp.run()
