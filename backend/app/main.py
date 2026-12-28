"""HTTP layer: routes only, logic lives in the other modules."""
from datetime import datetime, timedelta, timezone
import httpx
from fastapi import FastAPI, HTTPException
from . import ai, db
from .ranking import rank
from .schemas import DoneIn, NoteIn

app = FastAPI(title="AI organiser")
db.init()

def today():
    return datetime.now(timezone(timedelta(hours=2))).date()   # South African time

@app.post("/api/notes")
def add_note(note: NoteIn):
    try:
        result, engine = ai.extract(note.text, today())
    except (httpx.HTTPError, KeyError, ValueError) as err:
        raise HTTPException(502, f"The AI service failed ({type(err).__name__}). Check your .env and try again.")
    db.save(note.text, result)
    return {"summary": result.summary, "count": len(result.actions), "engine": engine}

@app.get("/api/actions")
def list_actions():
    return sorted((rank(a, today()) for a in db.actions()), key=lambda a: -a["score"])

@app.patch("/api/actions/{action_id}")
def update_action(action_id: int, body: DoneIn):
    if not db.set_done(action_id, body.done):
        raise HTTPException(404, "Action not found")
    return {"ok": True}
