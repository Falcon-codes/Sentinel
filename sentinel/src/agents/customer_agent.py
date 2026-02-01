from ..ingestion.models import Message
from ..processing.cleaner import TextCleaner
from ..intelligence.sentiment import SentimentAnalyzer
from ..intelligence.emotion import EmotionScorer
from ..scoring.risk_engine import RiskEngine
from ..alerts.notifier import Notifier

class CustomerIntelligenceAgent:
    def __init__(self):
        self.cleaner = TextCleaner()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.emotion_scorer = EmotionScorer()
        self.risk_engine = RiskEngine()
        self.notifier = Notifier()

    def process_message(self, message: Message):
        # 1. Clean
        cleaned_text = self.cleaner.clean(message.content)
        
        # 2. Analyze
        sentiment = self.sentiment_analyzer.analyze(cleaned_text)
        emotions = self.emotion_scorer.score(cleaned_text)
        
        # 3. Score
        churn_risk = self.risk_engine.calculate_churn_risk(sentiment, emotions)
        upsell_opportunity = self.risk_engine.calculate_upsell_opportunity(sentiment, emotions)
        
        # 4. Alert
        alerts = self.notifier.check_and_alert(message, churn_risk, upsell_opportunity, emotions)
        
        return {
            "original_message": message,
            "cleaned_text": cleaned_text,
            "sentiment": sentiment,
            "emotions": emotions,
            "churn_risk": churn_risk,
            "upsell_opportunity": upsell_opportunity,
            "alerts": alerts
        }
