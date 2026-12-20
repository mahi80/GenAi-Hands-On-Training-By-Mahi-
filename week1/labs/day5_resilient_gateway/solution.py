from typing import Protocol

class TransientProviderError(Exception):
    pass

class PermanentProviderError(Exception):
    pass

class Provider(Protocol):
    def generate(self, prompt: str) -> str: ...

def call_with_retry(provider: Provider, prompt: str, max_attempts: int = 3) -> str:
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")
    for attempt in range(max_attempts):
        try:
            return provider.generate(prompt)
        except TransientProviderError:
            if attempt == max_attempts - 1:
                raise
    raise RuntimeError("unreachable")
