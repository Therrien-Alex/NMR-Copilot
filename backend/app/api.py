from fastapi import APIRouter, HTTPException
from app.schemas import InterpretRequest, InterpretResponse
from app.services.spectrum_sim import simulate_spectrum
from app.services.peak_parser import parse_peak_list
from app.services.rules_engine import assign_fragments
from app.services.ai_interpreter import generate_interpretation

router = APIRouter(prefix="/api")


@router.post("/interpret", response_model=InterpretResponse)
def interpret_nmr(request: InterpretRequest):
    parsed_peaks = parse_peak_list(request.peak_list)
    if not parsed_peaks:
        raise HTTPException(
            status_code=400,
            detail="No peaks could be parsed. Try a format like: 7.25 (m, 5H), 3.82 (s, 3H)"
        )

    fragments = assign_fragments(parsed_peaks)

    interpretation = generate_interpretation(
        request=request,
        parsed_peaks=parsed_peaks,
        fragments=fragments
    )

    spectrum = simulate_spectrum([peak.model_dump() for peak in parsed_peaks])

    return {
        "parsed_peaks": parsed_peaks,
        "fragments": fragments,
        "ai_report": interpretation,
        "spectrum": spectrum
    }