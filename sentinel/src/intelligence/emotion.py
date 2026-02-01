class EmotionScorer:
    def __init__(self):
        self.emotions = {
            "anger": ["taya", "worst", "report", "useless", "stupid", "angry", "hate", "wahala"],
            "frustration": ["waiting", "slow", "why", "never", "issue", "crash", "fix"],
            "satisfaction": ["sweet", "good", "excellent", "love", "thanks", "well done"],
            "urgency": ["now", "asap", "emergency", "immediately", "quick"]
        }

    def score(self, text: str) -> dict:
        scores = {k: 0.0 for k in self.emotions.keys()}
        words = text.lower().split()
        
        for word in words:
            for emotion, keywords in self.emotions.items():
                if word in keywords:
                    scores[emotion] += 1.0
        
        # Normalize slightly if there are many matches for one emotion (simple cap)
        for k in scores:
            scores[k] = min(scores[k], 5.0)  # Max score of 5 per emotion
            
        return scores

    def get_dominant_emotion(self, scores: dict) -> str:
        dominant = max(scores, key=scores.get)
        return dominant if scores[dominant] > 0 else "neutral"
