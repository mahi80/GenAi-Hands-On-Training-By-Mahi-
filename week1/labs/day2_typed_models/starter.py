from pydantic import BaseModel, Field, field_validator

class SupportRequest(BaseModel):
    question: str = Field(...)
    @field_validator("question")
    @classmethod
    def validate_question(cls, value: str) -> str:
        # TODO: trim, reject blank, enforce max length 2000
        raise NotImplementedError

class SupportResponse(BaseModel):
    answer: str
    category: str
    confidence: float = Field(...)
    # TODO: enforce non-empty answer/category and confidence in [0, 1]
