# defines the expected input/output

from pydantic import BaseModel # defines data shapes in FastAPI
from typing import List, Optional

class AIFragment(BaseModel):
    label: str
    evidence: str
    confidence: str

class MostLikelyStructure(BaseModel):
    name: str
    formula: str
    confidence: str
    rationale: str

class AIReport(BaseModel):
    summary: str
    most_likely_structure: MostLikelyStructure
    fragments: List[AIFragment]
    ambiguity: str
    suggested_experiments: List[str]
    
class InterpretRequest(BaseModel): # ex. in FastAPI (JSON): { "nucleus": "1H", "peak_list": "7.25 (m, 5H), 3.8 (s, 3H)"}
    nucleus: str = "1H"
    solvent: Optional[str] = None
    field_mhz: Optional[int] = None
    peak_list: str
    sample_context: Optional[str] = None

class ParsedPeak(BaseModel):
    shift: str
    multiplicity: Optional[str] = None
    integration: Optional[float] = None

class InterpretResponse(BaseModel):
    parsed_peaks: List[ParsedPeak]
    fragments: List[str]
    ai_report: AIReport
    spectrum: List[SpectrumPoint]

class SpectrumPoint(BaseModel):
    ppm: float
    intensity: float