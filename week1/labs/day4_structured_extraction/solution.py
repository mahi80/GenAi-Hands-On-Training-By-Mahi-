import json
from pydantic import BaseModel, Field, ValidationError

class TicketExtraction(BaseModel):
    category: str = Field(..., min_length=1)
    urgency: str = Field(..., min_length=1)
    summary: str = Field(..., min_length=1)
    confidence: float = Field(..., ge=0, le=1)

class InvalidModelOutput(ValueError):
    pass

def parse_extraction(raw: str) -> TicketExtraction:
    try:
        return TicketExtraction.model_validate(json.loads(raw))
    except (json.JSONDecodeError, ValidationError, TypeError) as exc:
        raise InvalidModelOutput("Model output did not match the required schema") from exc
