from typing import List
from ..ingestion.models import Message

class ReportGenerator:
    def generate_report(self, processed_results: List[dict]) -> str:
        if not processed_results:
            return "No data to report."

        total_msgs = len(processed_results)
        risky_users = [r for r in processed_results if r['churn_risk'] > 50]
        happy_users = [r for r in processed_results if r['sentiment']['label'] == 'Positive']
        avg_sentiment = sum(r['sentiment']['score'] for r in processed_results) / total_msgs
        
        # Determine Mood Emoji
        if avg_sentiment > 0.2:
            mood = "😊 Positive"
        elif avg_sentiment < -0.1:
            mood = "😠 Frustrated"
        else:
            mood = "😐 Neutral"

        report = (
            f"📉 **Sentinel Status Report**\n"
            f"---------------------------\n"
            f"📊 **Volume**: {total_msgs} recent interactions\n"
            f"🌡️ **Global Mood**: {mood} ({avg_sentiment:.2f})\n"
            f"🔴 **Churn Risk**: {len(risky_users)} users flagged\n"
            f"🟢 **Opportunities**: {len(happy_users)} potential upsells\n\n"
        )
        
        if risky_users:
            report += "⚠️ **Critical Alerts**:\n"
            for r in risky_users[:3]:
                report += f"- {r['original_message'].sender_id}: Risk {r['churn_risk']:.0f} (Msg: {r['cleaned_text'][:20]}...)\n"

        return report
