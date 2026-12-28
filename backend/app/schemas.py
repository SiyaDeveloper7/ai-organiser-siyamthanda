"""Data shapes shared by the API and the AI layer."""
from datetime import date
from typing import Literal
from pydantic import BaseModel, Field

class Action(BaseModel):
    task: str = Field(min_length=1)
    owner: str | None = None      # None means the notes did not say
    due: date | None = None
    priority: Literal["high", "medium", "low"] = "medium"
    evidence: str = ""            # quote from the notes backing this item

class Extraction(BaseModel):
    summary: str
    actions: list[Action]

class NoteIn(BaseModel):
    text: str = Field(min_length=10, max_length=20000)

class DoneIn(BaseModel):
    done: bool
