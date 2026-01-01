"""Legacy Planner - Plan civilization-scale legacies"""
from .base import LlamaClient
class LegacyPlanner:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in long-term planning and legacy creation."
    def plan_legacy(self, civilization: str, timeframe: str) -> str:
        return self.client.generate(f"Plan legacy:\nCivilization: {civilization}\nTimeframe: {timeframe}\nInclude: 1. Legacy Vision 2. Achievements 3. Knowledge Preservation 4. Value Transmission 5. Physical Monuments 6. Information Storage 7. Successor Engagement 8. Adaptation Mechanisms", self.system_prompt)
