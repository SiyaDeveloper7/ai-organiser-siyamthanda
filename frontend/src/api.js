// The only file that talks to the backend
async function request(url, method = "GET", body) {
  const res = await fetch(url, { method, headers: { "Content-Type": "application/json" },
    body: body && JSON.stringify(body) });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(typeof err.detail === "string" ? err.detail : "Request failed. Notes need at least 10 characters.");
  }
  return res.json();
}
export const getActions = () => request("/api/actions");
export const addNote = (text) => request("/api/notes", "POST", { text });
export const setDone = (id, done) => request(`/api/actions/${id}`, "PATCH", { done });
