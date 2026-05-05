import { useState } from "react";
import "./styles.css";
import SpectrumPlot from "./components/SpectrumPlot";
import ParsedPeaks from "./components/ParsedPeaks";
import FragmentList from "./components/FragmentList";
import Interpretation from "./components/Interpretation";
import AIReport from "./components/AIReport";

const API_URL = "http://127.0.0.1:8000/api/interpret";

function App() {
  const [formData, setFormData] = useState({
    nucleus: "1H",
    solvent: "CDCl3",
    field_mhz: 400,
    peak_list: "4.2 (q, 2H), 2.05 (s, 3H), 1.3 (t, 3H)",
    sample_context: "C4H8O2",
  });

  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  function handleChange(e) {
    const { name, value } = e.target;

    setFormData({
      ...formData,
      [name]: name === "field_mhz" ? Number(value) : value,
    });
  }

  async function handleSubmit(e) {
    e.preventDefault();

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });

      if (!response.ok) {
        throw new Error(`Request failed with status ${response.status}`);
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="page">
      <h1>NMR Copilot</h1>
      <p className="subtitle">
        AI-assisted interpretation of reported NMR peak lists.
      </p>

      <form className="card" onSubmit={handleSubmit}>
        <div className="row">
          <label>
            Nucleus
            <input
              name="nucleus"
              value={formData.nucleus}
              onChange={handleChange}
            />
          </label>

          <label>
            Solvent
            <input
              name="solvent"
              value={formData.solvent}
              onChange={handleChange}
            />
          </label>

          <label>
            Field MHz
            <input
              name="field_mhz"
              type="number"
              value={formData.field_mhz}
              onChange={handleChange}
            />
          </label>
        </div>

        <label>
          Peak list
          <textarea
            name="peak_list"
            rows="6"
            value={formData.peak_list}
            onChange={handleChange}
          />
        </label>

        <label>
          Context
          <textarea
            name="sample_context"
            rows="3"
            value={formData.sample_context}
            onChange={handleChange}
          />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? "Interpreting..." : "Interpret"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {result && (
        <>
          <ParsedPeaks peaks={result.parsed_peaks} />
          <SpectrumPlot spectrum={result.spectrum} />
          <FragmentList fragments={result.fragments} />
          <AIReport report={result.ai_report} />

          <details className="card">
            <summary>Raw JSON</summary>
            <pre>{JSON.stringify(result, null, 2)}</pre>
          </details>
        </>
      )}

      <footer className="footer">
        <p>© 2026 Alexandre Therrien. NMR Copilot.</p>
        <p>Illustrative AI-assisted interpretation from reported peak lists only.</p>
      </footer>

    </main>
  );
}

export default App;