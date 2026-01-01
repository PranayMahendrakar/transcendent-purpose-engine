"""Existential Question Analyzer - Analyze fundamental questions"""
from .base import LlamaClient
class ExistentialQuestionAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in existential philosophy and fundamental inquiry."
    def analyze_question(self, question: str) -> str:
        return self.client.generate(f"Analyze existential question: {question}\nExplore: 1. Question Formulation 2. Historical Answers 3. Contemporary Views 4. Implications 5. Practical Relevance 6. Unanswerable Aspects 7. Action Guidance 8. Integration", self.system_prompt)
