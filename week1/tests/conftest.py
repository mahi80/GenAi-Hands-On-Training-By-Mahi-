"""Run the same tests against your code or the reference solution.

    pytest -q                       # tests your starter.py files (default)
    LAB_TARGET=solution pytest -q   # tests the reference solutions
"""
import importlib
import os
import sys

LABS = [
    "day1_token_budget",
    "day2_typed_models",
    "day3_prompt_harness",
    "day4_structured_extraction",
    "day5_resilient_gateway",
]

if os.getenv("LAB_TARGET", "starter") == "starter":
    for lab in LABS:
        sys.modules[f"labs.{lab}.solution"] = importlib.import_module(f"labs.{lab}.starter")
