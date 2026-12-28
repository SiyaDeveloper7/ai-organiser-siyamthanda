import { useState } from "react";
import { addNote } from "../api.js";

// Left panel: paste notes and see the summary
export default function NoteInput({ onSaved }) {
  const [text, setText] = useState("");
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  async function submit() {
    setBusy(true); setMessage("");
    try {
      const r = await addNote(text);
      const basic = r.engine === "basic" ? " (Basic mode: no AI key set.)" : "";
      setMessage(`${r.summary} Added ${r.count} actions.${basic}`);
      setText("");
      onSaved();
    } catch (e) { setMessage(e.message); }
    setBusy(false);
  }

  return (
    <aside>
      <h1>Sort my notes</h1>
      <textarea aria-label="Your notes" value={text} onChange={(e) => setText(e.target.value)}
        placeholder="Paste meeting notes or a voice-note transcript" />
      <button onClick={submit} disabled={busy || text.trim().length < 10}>
        {busy ? "Sorting…" : "Sort notes"}
      </button>
      <p aria-live="polite">{message}</p>
    </aside>
  );
}
