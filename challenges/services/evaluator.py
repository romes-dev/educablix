import os
import json
from typing import Dict


class MockEvaluator:
    def evaluate(self, code: str, prompt: str, language: str) -> Dict:
        # Naive heuristic for local testing only
        ok = 'print' in code or 'return' in code
        return {
            'is_correct': ok,
            'feedback': 'Parece correto!'.encode('utf-8').decode('utf-8') if ok else 'Revise sua lógica e tente novamente.',
            'hint': 'Considere usar condicionais (if/else) e operadores.'
        }


class OpenAIEvaluator:
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY')

    def evaluate(self, code: str, prompt: str, language: str) -> Dict:
        if not self.api_key:
            return MockEvaluator().evaluate(code, prompt, language)
        # Placeholder for OpenAI call; implement with openai SDK/HTTP in production
        # Return a structured response expected by callers
        return MockEvaluator().evaluate(code, prompt, language)

