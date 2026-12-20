import pytest
from labs.day5_resilient_gateway.solution import call_with_retry, TransientProviderError, PermanentProviderError

class FlakyProvider:
    def __init__(self, failures):
        self.failures = failures
        self.calls = 0
    def generate(self, prompt):
        self.calls += 1
        if self.calls <= self.failures:
            raise TransientProviderError("temporary")
        return "ok"

class BrokenProvider:
    def __init__(self):
        self.calls = 0
    def generate(self, prompt):
        self.calls += 1
        raise PermanentProviderError("bad credentials")

def test_retries_transient_then_succeeds():
    provider = FlakyProvider(2)
    assert call_with_retry(provider, "hello", 3) == "ok"
    assert provider.calls == 3

def test_retry_exhaustion():
    provider = FlakyProvider(5)
    with pytest.raises(TransientProviderError):
        call_with_retry(provider, "hello", 2)
    assert provider.calls == 2

def test_permanent_error_not_retried():
    provider = BrokenProvider()
    with pytest.raises(PermanentProviderError):
        call_with_retry(provider, "hello", 3)
    assert provider.calls == 1

def test_attempt_count_must_be_positive():
    with pytest.raises(ValueError):
        call_with_retry(FlakyProvider(0), "hello", 0)
