class RiskEngine:
    def calculate_churn_risk(self, sentiment_data: dict, emotion_data: dict) -> float:
        risk_score = 0.0
        
        # Base risk on sentiment
        if sentiment_data['label'] == 'Negative':
            risk_score += 40
            risk_score += abs(sentiment_data['score']) * 20  # Deeper negative = higher risk
            
        # Add risk from emotions
        risk_score += emotion_data.get('anger', 0) * 15
        risk_score += emotion_data.get('frustration', 0) * 10
        
        # Cap at 100
        return min(risk_score, 100.0)

    def calculate_upsell_opportunity(self, sentiment_data: dict, emotion_data: dict) -> float:
        opportunity_score = 0.0
        
        if sentiment_data['label'] == 'Positive':
            opportunity_score += 50
            
        opportunity_score += emotion_data.get('satisfaction', 0) * 15
        
        return min(opportunity_score, 100.0)
