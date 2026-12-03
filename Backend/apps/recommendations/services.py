from .engine import RecommendationEngine

class RecommendationService:

    def __init__(self):
        self.engine = RecommendationEngine()

    def generate(self, symmetry_result):
        return self.engine.generate(symmetry_result)