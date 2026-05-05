function AIReport({ report }) {
  if (!report) return null;

  return (
    <section className="card">
      <h2>Interpretation by OpenAi GPT-5.4-mini</h2>

      <p>{report.summary}</p>

        {report.most_likely_structure && (
  <>
        <h3>Most Likely Structure</h3>
        <p>
        <strong>{report.most_likely_structure.name}</strong>
        {report.most_likely_structure.formula &&
            ` (${report.most_likely_structure.formula})`}
        {" — "}
        {report.most_likely_structure.rationale}
        </p>
        <p className="confidence">
        Confidence: {report.most_likely_structure.confidence}
        </p>
    </>
    )}

      <h3>Likely Fragments</h3>
      <ul className="fragment-list">
        {report.fragments?.map((f, i) => (
            <li key={i}>
            <div className="fragment-line">
                <strong>{f.label}</strong> — {f.evidence}
            </div>
            <div className="confidence">Confidence: {f.confidence}</div>
            </li>
        ))}
        </ul>

      {report.ambiguity && (
        <>
          <h3>Ambiguity</h3>
          <p>{report.ambiguity}</p>
        </>
      )}

      {report.suggested_experiments?.length > 0 && (
        <>
          <h3>Suggested Experiments</h3>
          <ul>
            {report.suggested_experiments.map((exp, i) => (
              <li key={i}>{exp}</li>
            ))}
          </ul>
        </>
      )}
    </section>
  );
}

export default AIReport;