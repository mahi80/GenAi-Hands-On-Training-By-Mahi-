from dataclasses import dataclass

@dataclass(frozen=True)
class BudgetResult:
    estimated_input_tokens: int
    reserved_output_tokens: int
    context_limit: int
    fits: bool

def estimate_tokens(text: str) -> int:
    # TODO: implement an approximate character-based estimate.
    raise NotImplementedError

def calculate_budget(text: str, context_limit: int, reserved_output_tokens: int) -> BudgetResult:
    # TODO: validate limits and include reserved output in the budget.
    raise NotImplementedError
