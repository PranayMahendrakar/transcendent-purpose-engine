"""Civilization Compass - Guide civilization direction"""
from .base import LlamaClient
class CivilizationCompass:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in civilization guidance and development."
    def provide_direction(self, current_state: str) -> str:
        return self.client.generate(f"Provide civilization direction:\nCurrent: {current_state}\nGuide: 1. Direction Assessment 2. Optimal Paths 3. Warning Signs 4. Opportunities 5. Priorities 6. Trade-offs 7. Coordination Needs 8. Action Items", self.system_prompt)
