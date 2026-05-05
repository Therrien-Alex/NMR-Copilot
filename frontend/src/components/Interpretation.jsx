function Interpretation({ text }) {
  if (!text) return null;

  return (
    <section className="card">
      <h2>Interpretation</h2>
      <p>{text}</p>
    </section>
  );
}

export default Interpretation;