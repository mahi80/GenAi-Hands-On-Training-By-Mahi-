from pydantic import BaseModel, Field, field_validator

class SupportRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)
    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("question must not be blank")
        return value

class SupportResponse(BaseModel):
    answer: str = Field(..., min_length=1)
    category: str = Field(..., min_length=1)
    confidence: float = Field(..., ge=0.0, le=1.0)
