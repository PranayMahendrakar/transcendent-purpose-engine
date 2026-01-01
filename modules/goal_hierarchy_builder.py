"""Goal Hierarchy Builder - Build hierarchical goal structures"""
from .base import LlamaClient
class GoalHierarchyBuilder:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in goal theory and planning."
    def build_hierarchy(self, ultimate_goal: str) -> str:
        return self.client.generate(f"Build goal hierarchy for: {ultimate_goal}\nStructure: 1. Ultimate Goal 2. Terminal Goals 3. Instrumental Goals 4. Milestones 5. Dependencies 6. Conflicts 7. Prioritization 8. Flexibility 9. Measurement 10. Revision Process", self.system_prompt)
