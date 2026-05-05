function FragmentList({ fragments }) {
  if (!Array.isArray(fragments) || fragments.length === 0) return null;

  return (
    <section className="card">
      <h2>Fragment Hints</h2>
      <ul>
        {fragments.map((fragment, index) => (
          <li key={index}>{fragment}</li>
        ))}
      </ul>
    </section>
  );
}

export default FragmentList;