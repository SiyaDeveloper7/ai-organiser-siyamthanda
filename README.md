# Sort my notes

Paste messy notes and get a summary, action items and a ranked "Do now" list.

## Run it
    cp .env.example .env    # add your API key and model
    docker compose up --build
Open http://localhost:8080. Without a key it runs in a basic keyword mode, which is not AI.

## Structure
- `backend/app/main.py` routes, `ai.py` model calls, `db.py` SQL, `ranking.py` rules, `schemas.py` data shapes
- `frontend/src/api.js` backend calls, `App.jsx` state, `components/` display
- `samples/` three test inputs

## Decisions
- Items are grouped by urgency, and each says why it was ranked there.
- Missing owners and dates are flagged, never guessed (the prompt forbids it).
- Each item carries a quote, and the backend checks the quote exists in your notes. This does not prove the item is correct.
- SQLite in a Docker volume is enough for one user.

## How I used AI
Claude wrote the first version of this code. TODO: describe what you tested and changed.

## Where the AI got it wrong
TODO: record a real example from your own testing and how you fixed it.

## With more time
Edit items, automated tests, search past notes, group by project.
Known limits: single user, no login, pasting the same notes twice duplicates items.
