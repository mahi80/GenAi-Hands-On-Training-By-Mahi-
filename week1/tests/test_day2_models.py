import pytest
from pydantic import ValidationError
from labs.day2_typed_models.solution import SupportRequest, SupportResponse

def test_request_trims_question():
    assert SupportRequest(question="  Help me  ").question == "Help me"

def test_request_rejects_blank():
    with pytest.raises(ValidationError):
        SupportRequest(question="   ")

def test_request_rejects_too_long():
    with pytest.raises(ValidationError):
        SupportRequest(question="x" * 2001)

def test_response_validates_confidence():
    with pytest.raises(ValidationError):
        SupportResponse(answer="ok", category="billing", confidence=1.5)
