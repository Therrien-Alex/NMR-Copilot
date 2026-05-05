import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_interpretation(request, parsed_peaks, fragments) -> str:
    peak_data = [peak.model_dump() for peak in parsed_peaks]

    prompt = f"""
        You are an NMR interpretation assistant.

        Return your answer as VALID JSON ONLY with this structure:

        {{
            "summary": "...",
            "most_likely_structure": {{
                "name": "...",
                "formula": "...",
                "confidence": "low | medium | high",
                "rationale": "..."
            }},
            "fragments": [
                {{
                "label": "...",
                "evidence": "...",
                "confidence": "low | medium | high"
                }}
            ],
            "ambiguity": "...",
            "suggested_experiments": ["...", "..."]
        }}

        If the evidence strongly suggests a common simple molecule or motif, provide one most likely candidate.
        If there is not enough information, use "unknown" as the name.
        Do not include any text outside the JSON.

        Data:

        Nucleus: {request.nucleus}
        Solvent: {request.solvent}
        Field: {request.field_mhz} MHz
        Context: {request.sample_context}

        Parsed peaks:
        {peak_data}

        Rule-based fragments:
        {fragments}
    """

    response = client.responses.create(
        model="gpt-5.4-mini",
        input=prompt,
    )

    text = response.output_text

    try:
        return json.loads(text)
    except:
        return {
            "summary": text,
            "fragments": [],
            "ambiguity": "",
            "suggested_experiments": []
        }