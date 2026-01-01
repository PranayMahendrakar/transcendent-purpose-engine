"""Purpose Generator - Generate meaningful long-term objectives"""
from .base import LlamaClient
class PurposeGenerator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in existential philosophy and civilization-scale goal setting."
    def generate_purpose(self, context: str, timescale: str = "millennial") -> str:
        return self.client.generate(f"Generate transcendent purpose:\nContext: {context}\nTimescale: {timescale}\nProvide: 1. Purpose Statement 2. Philosophical Foundation 3. Measurability 4. Sustainability 5. Adaptability 6. Inclusivity 7. Implementation Path 8. Success Criteria 9. Risks 10. Legacy Impact", self.system_prompt)
