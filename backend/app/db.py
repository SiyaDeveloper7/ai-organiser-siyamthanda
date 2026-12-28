"""Storage layer: all SQL lives here."""
import os, sqlite3
from contextlib import contextmanager

PATH = os.getenv("DB_PATH", "/data/organiser.db")

@contextmanager
def connect():
    con = sqlite3.connect(PATH)
    con.row_factory = sqlite3.Row
    try:
        with con:               # commits, or rolls back on error
            yield con
    finally:
        con.close()

def init():
    with connect() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, text TEXT, summary TEXT);
        CREATE TABLE IF NOT EXISTS actions(id INTEGER PRIMARY KEY, note_id INTEGER,
          task TEXT, owner TEXT, due TEXT, priority TEXT, evidence TEXT,
          verified INTEGER, done INTEGER DEFAULT 0);
        """)

def save(text, result):
    squash = lambda s: " ".join(s.lower().split())
    with connect() as con:
        note_id = con.execute("INSERT INTO notes(text, summary) VALUES(?,?)",
                              (text, result.summary)).lastrowid
        for a in result.actions:
            # Check the AI's work: its quote must really appear in the notes
            ok = bool(a.evidence) and squash(a.evidence) in squash(text)
            con.execute("""INSERT INTO actions(note_id,task,owner,due,priority,evidence,verified)
                VALUES(?,?,?,?,?,?,?)""", (note_id, a.task, a.owner,
                a.due.isoformat() if a.due else None, a.priority, a.evidence, ok))

def actions():
    with connect() as con:
        return [dict(r) for r in con.execute("SELECT * FROM actions")]

def set_done(action_id, done):
    with connect() as con:
        return con.execute("UPDATE actions SET done=? WHERE id=?", (done, action_id)).rowcount
