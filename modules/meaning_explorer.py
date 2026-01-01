"""Meaning Explorer - Explore sources of cosmic meaning"""
from .base import LlamaClient
class MeaningExplorer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in existential philosophy and meaning theory."
    def explore_meaning(self, domain: str) -> str:
        return self.client.generate(f"Explore meaning in: {domain}\nExamine: 1. Meaning Sources 2. Philosophical Frameworks 3. Subjective vs Objective 4. Creation vs Discovery 5. Individual vs Collective 6. Temporal Aspects 7. Purpose Derivation 8. Practical Application", self.system_prompt)
