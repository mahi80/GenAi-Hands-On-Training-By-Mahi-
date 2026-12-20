from labs.day1_token_budget.solution import estimate_tokens, calculate_budget

def test_empty_text_is_zero_tokens():
    assert estimate_tokens("") == 0

def test_estimate_rounds_up():
    assert estimate_tokens("12345") == 2

def test_budget_reserves_output():
    result = calculate_budget("12345678", 4, 2)
    assert result.estimated_input_tokens == 2
    assert result.fits is True

def test_over_budget_fails():
    assert calculate_budget("x" * 40, 5, 1).fits is False
