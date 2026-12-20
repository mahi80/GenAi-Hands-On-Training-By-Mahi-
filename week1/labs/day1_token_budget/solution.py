from dataclasses import dataclass
import math

@dataclass(frozen=True)
class BudgetResult:
    estimated_input_tokens: int
    reserved_output_tokens: int
    context_limit: int
    fits: bool

def estimate_tokens(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return math.ceil(len(text) / 4) if text else 0

def calculate_budget(text: str, context_limit: int, reserved_output_tokens: int) -> BudgetResult:
    if context_limit <= 0:
        raise ValueError("context_limit must be positive")
    if reserved_output_tokens < 0:
        raise ValueError("reserved_output_tokens cannot be negative")
    estimated = estimate_tokens(text)
    return BudgetResult(estimated, reserved_output_tokens, context_limit,
                        estimated + reserved_output_tokens <= context_limit)
