from typing import Protocol

class TransientProviderError(Exception):
    pass

class PermanentProviderError(Exception):
    pass

class Provider(Protocol):
    def generate(self, prompt: str) -> str: ...

def call_with_retry(provider: Provider, prompt: str, max_attempts: int = 3) -> str:
    # TODO: validate attempts, retry transient failures only, bound attempts.
    raise NotImplementedError
