import { useState } from "react";

export default function ChatInput({ onSubmit, loading }) {
  const [query, setQuery] = useState("");

  function handleSubmit(event) {
    event.preventDefault();
    const trimmed = query.trim();
    if (!trimmed || loading) return;
    onSubmit(trimmed);
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-3">
      <label
        htmlFor="query"
        className="block font-display text-sm tracking-wide text-ink/70"
      >
        Ask StudyBuddy
      </label>
      <textarea
        id="query"
        value={query}
        onChange={(event) => setQuery(event.target.value)}
        placeholder="Explain DBMS normalization and give me interview questions…"
        rows={3}
        disabled={loading}
        className="w-full resize-none rounded-lg border border-ink/15 bg-white/70 px-4 py-3 font-body text-base text-ink placeholder:text-ink/35 shadow-sm outline-none transition focus:border-moss focus:ring-2 focus:ring-moss/25 disabled:opacity-60"
      />
      <button
        type="submit"
        disabled={loading || !query.trim()}
        className="inline-flex items-center gap-2 rounded-md bg-moss px-5 py-2.5 font-body text-sm font-medium text-parchment shadow-sm transition hover:bg-moss/90 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {loading ? (
          <>
            <span className="h-2 w-2 animate-pulse rounded-full bg-parchment" />
            Thinking…
          </>
        ) : (
          "Send"
        )}
      </button>
    </form>
  );
}
