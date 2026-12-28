// One group of action items
export default function ActionList({ title, tone, items, onToggle }) {
  if (!items.length) return null;
  return (
    <div className={`group ${tone}`}>
      <h2>{title} ({items.length})</h2>
      <ul>
        {items.map((a) => (
          <li key={a.id}>
            <input type="checkbox" checked={!!a.done} onChange={() => onToggle(a)} aria-label={`Done: ${a.task}`} />
            <div>
              <strong>{a.task}</strong>
              <small>{a.owner || "No owner"}, {a.due || "no date"}. Ranked by {a.why}.</small>
              <details>
                <summary>{a.verified ? "Source in your notes" : "Check this: quote not found in notes"}</summary>
                <q>{a.evidence}</q>
              </details>
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}
