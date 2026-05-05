import factoryModule from "react-plotly.js/factory.js";
import Plotly from "plotly.js-dist-min";

const createPlotlyComponent = factoryModule.default || factoryModule;
const Plot = createPlotlyComponent(Plotly);

function SpectrumPlot({ spectrum }) {
  if (!Array.isArray(spectrum) || spectrum.length === 0) {
    return (
      <section className="card">
        <h2>Simulated Spectrum</h2>
        <p>No spectrum data available.</p>
      </section>
    );
  }

  const xValues = spectrum.map((point) => point.ppm);
  const yValues = spectrum.map((point) => point.intensity);

  return (
    <section className="card">
      <h2>Simulated Spectrum</h2>

      <Plot
        data={[
          {
            x: xValues,
            y: yValues,
            type: "scatter",
            mode: "lines",
            name: "Simulated spectrum",
          },
        ]}
        layout={{
          autosize: true,
          height: 420,
          xaxis: {
            title: { text: "Chemical shift (ppm)" },
            autorange: "reversed",
          },
          yaxis: {
            title: { text: "Intensity" },
          },
        }}
        config={{
          responsive: true,
          displaylogo: false,
        }}
        style={{ width: "100%" }}
      />
    </section>
  );
}

export default SpectrumPlot;