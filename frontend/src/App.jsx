import { useEffect, useState } from "react";
import * as api from "./api.js";
import NoteInput from "./components/NoteInput.jsx";
import ActionList from "./components/ActionList.jsx";

const GROUPS = [["now", "Do now"], ["unclear", "Needs a name or date"], ["later", "Coming up"], ["done", "Done"]];

// Holds shared state; components only display it
export default function App() {
  const [actions, setActions] = useState([]);
  const [error, setError] = useState("");
  const refresh = () => api.getActions().then(setActions).catch((e) => setError(e.message));
  useEffect(() => { refresh(); }, []);

  const toggle = (a) => api.setDone(a.id, !a.done).then(refresh).catch((e) => setError(e.message));

  return (
    <main>
      <NoteInput onSaved={refresh} />
      <section>
        {error && <p role="alert">{error}</p>}
        {!actions.length && <p>No actions yet. Paste some notes to get started.</p>}
        {GROUPS.map(([key, title]) => (
          <ActionList key={key} tone={key} title={title} onToggle={toggle}
            items={actions.filter((a) => (a.done ? "done" : a.bucket) === key)} />
        ))}
      </section>
    </main>
  );
}
