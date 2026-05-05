function ParsedPeaks({ peaks }) {
  if (!Array.isArray(peaks) || peaks.length === 0) return null;

  return (
    <section className="card">
      <h2>Parsed Peaks</h2>
      <table>
        <thead>
          <tr>
            <th>Shift</th>
            <th>Multiplicity</th>
            <th>Integration</th>
          </tr>
        </thead>
        <tbody>
          {peaks.map((peak, index) => (
            <tr key={index}>
              <td>{peak.shift} ppm</td>
              <td>{peak.multiplicity ?? "-"}</td>
              <td>{peak.integration ?? "-"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

export default ParsedPeaks;