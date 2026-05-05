# NMR Copilot

AI-assisted interpretation of reported NMR peak lists.

![NMR Copilot screenshot](screenshots/home.png)

This project parses user-entered NMR peak lists, simulates an illustrative spectrum, applies rule-based chemical heuristics, and generates a structured AI interpretation.

## Features

- Peak list parsing, e.g. `7.28–7.35 (m, 5H), 3.82 (s, 3H)`
- Simulated spectrum visualization
- Rule-based fragment identification
- Structured AI report:
  - Summary
  - Most likely structure with rationale
  - Fragment hints
  - Ambiguity analysis
  - Suggested experiments

## Screenshots

### Simulated Spectrum

![Simulated spectrum](screenshots/spectrum.png)

### AI Report

![AI report](screenshots/report.png)

## Example

Input:

```text
7.28–7.35 (m, 5H), 3.82 (s, 3H), 2.13 (s, 3H)
```

Output:

- Aromatic system detected
- Methoxy group likely
- Suggested candidate structure
- Clean visual spectrum

## Tech Stack

Frontend:

- React
- Vite
- Plotly

Backend:

- FastAPI
- Pydantic

AI:

- OpenAI API with structured JSON output

## Running Locally

### Backend

Run from the project root:

```bash
cd backend
py -m pip install -r requirements.txt
```

Create `backend/.env`:

```env
OPENAI_API_KEY=your_key_here
```

Run the backend:

```bash
py -m uvicorn app.main:app --reload
```

### Frontend

Run from the project root:

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

## Notes

- Spectrum visualization is illustrative, not a physical simulation.
- Input is based on reported peak lists, not raw FID data.
- AI output is probabilistic and should be treated as a candidate interpretation.
- An OpenAI API key is required for AI-generated interpretation.

## Future Improvements

- Peak-to-fragment highlighting
- Support for 13C and 2D NMR
- Better multiplet modeling
- Report export as PDF or Markdown
- Dataset-based validation

## Why This Project

This project bridges chemistry expertise with modern AI tooling by combining:

- deterministic parsing
- domain heuristics
- structured LLM output

The goal is to demonstrate how chemistry knowledge and software development can be combined into a practical scientific assistant.

## Author

Alexandre Therrien