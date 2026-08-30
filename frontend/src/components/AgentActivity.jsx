const STEP_LABELS = {
  Orchestrator: "Orchestrator",
  "Study Agent": "Study Agent",
  "Quiz Agent": "Quiz Agent",
  "Response Agent": "Response Agent",
};

function stepName(activityEntry) {
  // Entries look like "Study Agent completed" — strip the verb.
  return activityEntry.replace(/\s+completed$/i, "");
}

export default function AgentActivity({ activity, loading }) {
  const hasActivity = activity.length > 0;

  return (
    <div className="rounded-lg border border-ink/10 bg-white/50 p-5">
      <h2 className="font-display text-sm tracking-wide text-ink/70">
        Agent Activity
      </h2>

      {!hasActivity && !loading && (
        <p className="mt-3 font-body text-sm text-ink/40">
          Nothing has run yet.
        </p>
      )}

      {!hasActivity && loading && (
        <div className="mt-3 flex items-center gap-2 font-body text-sm text-ink/50">
          <span className="h-2 w-2 animate-pulse rounded-full bg-clay" />
          Running the workflow…
        </div>
      )}

      {hasActivity && (
        <ol className="mt-3 space-y-2">
          {activity.map((entry, index) => (
            <li
              key={`${entry}-${index}`}
              className="flex items-center gap-2.5 font-body text-sm text-ink/80"
            >
              <span className="flex h-4 w-4 flex-none items-center justify-center rounded-full bg-moss text-[10px] font-bold text-parchment">
                ✓
              </span>
              {STEP_LABELS[stepName(entry)] ?? stepName(entry)}
            </li>
          ))}
        </ol>
      )}
    </div>
  );
}
