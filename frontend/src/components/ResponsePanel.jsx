import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import "katex/dist/katex.min.css";

export default function ResponsePanel({ response, error, loading }) {
  return (
    <div className="rounded-lg border border-ink/10 bg-white/50 p-5">
      <h2 className="font-display text-sm tracking-wide text-ink/70">
        Response
      </h2>

      {error && (
        <div className="mt-3 rounded-md border border-clay/30 bg-clay/10 px-4 py-3 font-body text-sm text-clay">
          {error}
        </div>
      )}

      {!error && !response && !loading && (
        <p className="mt-3 font-body text-sm text-ink/40">
          Ask a question above to get started.
        </p>
      )}

      {!error && !response && loading && (
        <p className="mt-3 font-body text-sm text-ink/40">
          Preparing your answer…
        </p>
      )}

      {!error && response && (
        <div className="prose prose-sm mt-3 max-w-none font-body text-ink prose-headings:font-display prose-headings:text-ink prose-strong:text-ink">
          <ReactMarkdown
            remarkPlugins={[remarkMath]}
            rehypePlugins={[rehypeKatex]}
          >
            {response}
          </ReactMarkdown>
        </div>
      )}
    </div>
  );
}