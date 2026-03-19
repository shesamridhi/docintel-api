from pydantic import BaseModel
from typing import Any, Dict, List, Optional

class ExtractionRequest(BaseModel):
    document_text: str

class ExtractionResponse(BaseModel):
    domain: str
    extracted_data: Dict[str, Any]
    overall_confidence: float
    completeness: str
    warnings: List[str]
    processing_time_seconds: float
