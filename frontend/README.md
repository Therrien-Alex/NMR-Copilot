NMR Copilot

AI-assisted interpretation of reported NMR peak lists.

This project parses user-entered NMR peak lists, simulates an illustrative spectrum, applies rule-based chemical heuristics, and generates a structured AI interpretation.

Features
Peak list parsing (e.g. 7.28–7.35 (m, 5H), 3.82 (s, 3H))
Simulated spectrum visualization
Rule-based fragment identification
Structured AI report:
Summary
Most likely structure (with rationale)
Fragment hints
Ambiguity analysis
Suggested experiments
Example

Input:

7.28–7.35 (m, 5H), 3.82 (s, 3H), 2.13 (s, 3H)

Output:

Aromatic system detected
Methoxy group likely
Suggested candidate structure
Clean visual spectrum
Tech Stack

Frontend:

React (Vite)
Plotly (spectrum visualization)

Backend:

FastAPI
Pydantic

AI:

OpenAI API (structured JSON output)
Running locally
Backend
cd backend
pip install -r requirements.txt

Create .env:

OPENAI_API_KEY=your_key_here

Run:

uvicorn app.main:app --reload
Frontend
cd frontend
npm install
npm run dev

Open:

http://localhost:5173
Notes
Spectrum is illustrative (not a physical simulation)
Input is based on reported peak lists, not raw FID data
AI output is probabilistic and not definitive
Future improvements
Peak → fragment highlighting
Support for 13C / 2D NMR
Better multiplet modeling
Export reports (PDF / Markdown)
Dataset-based validation
Author

Alexandre Therrien

Why this project

Bridges chemistry expertise with modern AI tooling by combining:

deterministic parsing
domain heuristics
structured LLM output