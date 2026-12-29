
import { useRef, useState } from "react";
import Markdown from "react-markdown";
import "./App.css";

const API_URL = `${import.meta.env.VITE_API_URL}/analyze`;

const SAMPLE = `def calculate_total(numbers):
    total = 0

    for num in numbers:
        total += num

    return total


numbers = [10, 20, 30, 40]
print(calculate_total(numbers))`;

function App() {
  const [code, setCode] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [tab, setTab] = useState("report");
  const [copied, setCopied] = useState(false);
  const gutter = useRef(null);

  const lines = code.split("\n").length;

  const reset = (next) => {
    setCode(next);
    setResult(null);
    setError("");
  };

  const analyzeCode = async () => {
    if (loading) return;

    if (!code.trim()) {
      setError("Paste some code before analyzing.");
      return;
    }

    if (!API_URL || API_URL.includes("undefined")) {
      setError("Backend URL is not configured. Check Vercel environment variables.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);
    setCopied(false);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ code }),
      });

      if (!response.ok) {
        setError(
          `The server returned ${response.status}. Check the FastAPI logs.`
        );
        return;
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(
        "Can't reach the backend. Please check your internet connection or backend server."
      );
    } finally {
      setLoading(false);
    }
  };

  const onKeyDown = (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      analyzeCode();
    } else if (e.key === "Tab" && !e.shiftKey) {
      e.preventDefault();
      const el = e.target;
      el.setRangeText("    ", el.selectionStart, el.selectionEnd, "end");
      setCode(el.value);
    } else if (e.key === "Escape") {
      e.target.blur();
    }
  };

  const copyJson = async () => {
    try {
      await navigator.clipboard.writeText(
        JSON.stringify(result, null, 2)
      );
      setCopied(true);
    } catch {
      setError("Couldn't copy to the clipboard.");
    }
  };

  const scores = result && [
    ["Human-written", result.human_percentage, "human"],
    ["AI-generated", result.ai_percentage, "ai"],
  ];

  return (
    <div className="ide">
      <header className="topbar">
        <h1>CodeAnalyze AI</h1>
        <span className="muted">Code authorship analyzer</span>

        <button
          className="run"
          onClick={analyzeCode}
          disabled={loading}
        >
          {loading ? "Analyzing…" : "Analyze code"}{" "}
          <kbd>Ctrl/⌘ ↵</kbd>
        </button>
      </header>

      <main className="split">
        <section className="pane">
          <div className="bar">
            <span className="file">main.py</span>
            <span className="spacer" />

            <button onClick={() => reset(SAMPLE)}>
              Load sample
            </button>

            <button onClick={() => reset("")}>
              Clear
            </button>
          </div>

          <div className="editor">
            <pre
              className="gutter"
              ref={gutter}
              aria-hidden="true"
            >
              {Array.from(
                { length: lines },
                (_, i) => i + 1
              ).join("\n")}
            </pre>

            <textarea
              aria-label="Source code"
              value={code}
              wrap="off"
              spellCheck="false"
              autoCapitalize="off"
              autoCorrect="off"
              placeholder="# Paste your Python code here"
              onChange={(e) => setCode(e.target.value)}
              onKeyDown={onKeyDown}
              onScroll={(e) => {
                if (gutter.current) {
                  gutter.current.scrollTop = e.target.scrollTop;
                }
              }}
            />
          </div>
        </section>

        <section className="pane">
          <div className="bar">
            {["report", "json"].map((t) => (
              <button
                key={t}
                className={tab === t ? "active" : ""}
                onClick={() => setTab(t)}
              >
                {t === "report" ? "Report" : "Raw JSON"}
              </button>
            ))}

            <span className="spacer" />

            {result && (
              <button onClick={copyJson}>
                {copied ? "Copied" : "Copy JSON"}
              </button>
            )}
          </div>

          <div className="output" aria-live="polite">
            {error && <p className="error">{error}</p>}

            {loading && (
              <p className="muted pulse">
                Running the ML model and local Llama…
              </p>
            )}

            {!result && !loading && !error && (
              <p className="muted">
                No results yet. Paste code or load the sample, then analyze it.
              </p>
            )}

            {result && tab === "json" && (
              <pre>{JSON.stringify(result, null, 2)}</pre>
            )}

            {result && tab === "report" && (
              <>
                <h2>{result.prediction}</h2>

                <p className="muted">
                  Model score {(result.confidence * 100).toFixed(2)}%
                </p>

                {scores.map(([label, value, kind]) => (
                  <div className={`score ${kind}`} key={kind}>
                    <div>
                      <span>{label} score</span>
                      <b>{value}%</b>
                    </div>

                    <div className="track">
                      <i style={{ width: `${value}%` }} />
                    </div>
                  </div>
                ))}

                <h3>Extracted features</h3>

                <table>
                  <tbody>
                    {Object.entries(result.features || {}).map(
                      ([name, value]) => (
                        <tr key={name}>
                          <th>{name}</th>
                          <td>
                            {typeof value === "object"
                              ? JSON.stringify(value)
                              : String(value)}
                          </td>
                        </tr>
                      )
                    )}
                  </tbody>
                </table>

                <h3>AI explanation</h3>

                <div className="markdown">
                  <Markdown>
                    {result.explanation ||
                      "No explanation was returned."}
                  </Markdown>
                </div>

                <p className="muted small">
                  These are experimental model scores, not proof of
                  authorship or the share of code written by AI.
                </p>
              </>
            )}
          </div>
        </section>
      </main>

      <footer className="status">
        <span>Python</span>
        <span>{lines} lines</span>
        <span>{code.length} characters</span>
        <span className="spacer" />
        <span>{API_URL}</span>
      </footer>
    </div>
  );
}

export default App;