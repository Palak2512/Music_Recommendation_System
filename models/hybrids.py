from models.content_based import ContentBasedRecommender

class HybridRecommender:
    def __init__(self):
        self.content_model = ContentBasedRecommender()
        self.content_model.fit()

    def recommend(self, track_name, top_n=5):
        recommendations = self.content_model.recommend(track_name, top_n)
        return recommendations
