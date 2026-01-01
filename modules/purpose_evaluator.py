"""Purpose Evaluator - Evaluate proposed purposes"""
from .base import LlamaClient
class PurposeEvaluator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in evaluating purposes and goals."
    def evaluate_purpose(self, purpose: str) -> str:
        return self.client.generate(f"Evaluate purpose: {purpose}\nAssess: 1. Coherence 2. Achievability 3. Desirability 4. Sustainability 5. Inclusivity 6. Adaptability 7. Meaningfulness 8. Overall Score 9. Improvements 10. Recommendation", self.system_prompt)
