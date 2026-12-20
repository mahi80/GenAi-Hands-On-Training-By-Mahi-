import json
from pydantic import BaseModel, Field

class TicketExtraction(BaseModel):
    category: str = Field(..., min_length=1)
    urgency: str = Field(..., min_length=1)
    summary: str = Field(..., min_length=1)
    confidence: float = Field(..., ge=0, le=1)

class InvalidModelOutput(ValueError):
    pass

def parse_extraction(raw: str) -> TicketExtraction:
    # TODO: parse JSON and validate; normalize parse/schema failures.
    raise NotImplementedError
