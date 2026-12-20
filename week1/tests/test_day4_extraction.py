import pytest
from labs.day4_structured_extraction.solution import parse_extraction, InvalidModelOutput

def test_valid_extraction():
    result = parse_extraction('{"category":"billing","urgency":"low","summary":"Invoice copy","confidence":0.9}')
    assert result.category == "billing"

@pytest.mark.parametrize("raw", [
    "{bad json}",
    '{"category":"billing"}',
    '{"category":"billing","urgency":"low","summary":"x","confidence":2}',
])
def test_invalid_output_is_rejected(raw):
    with pytest.raises(InvalidModelOutput):
        parse_extraction(raw)
