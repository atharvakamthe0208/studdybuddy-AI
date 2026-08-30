import { useState } from "react";

import AgentActivity from "./components/AgentActivity.jsx";
import ChatInput from "./components/ChatInput.jsx";
import ResponsePanel from "./components/ResponsePanel.jsx";
import { sendChatQuery } from "./services/api.js";

export default function App() {
  const [loading, setLoading] = useState(false);
  const [activity, setActivity] = useState([]);
  const [response, setResponse] = useState("");
  const [error, setError] = useState("");

  async function handleSubmit(query) {
    setLoading(true);
    setError("");
    setResponse("");
    setActivity([]);

    try {
      const data = await sendChatQuery(query);
      setActivity(data.activity);
      setResponse(data.response);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-parchment">
      <div className="mx-auto max-w-2xl px-6 py-12">
        <header className="mb-10 text-center">
          <p className="font-body text-xs uppercase tracking-[0.2em] text-clay">
            Multi-Agent Learning Assistant
          </p>
          <h1 className="mt-2 font-display text-4xl font-semibold text-ink">
            StudyBuddy AI
          </h1>
        </header>

        <main className="space-y-6">
          <section className="rounded-lg border border-ink/10 bg-white/50 p-5">
            <ChatInput onSubmit={handleSubmit} loading={loading} />
          </section>

          <AgentActivity activity={activity} loading={loading} />

          <ResponsePanel response={response} error={error} loading={loading} />
        </main>
      </div>
    </div>
  );
}
