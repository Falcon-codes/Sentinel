class Notifier:
    def check_and_alert(self, message, risk_score, upsell_score, emotions):
        alerts = []
        
        # Risk Alerts
        if risk_score > 70:
            alerts.append(f"[red]CRITICAL CHURN RISK (Score: {risk_score})[/red] - User {message.sender_id} is angry!")
            alerts.append(f"Action: Alert sent to #customer-success-emergency")
            
        elif risk_score > 40:
             alerts.append(f"[yellow]WARN (Score: {risk_score})[/yellow] - Monitor User {message.sender_id}")

        # Opportunity Alerts
        if upsell_score > 70:
            alerts.append(f"[green]UPSELL OPPORTUNITY (Score: {upsell_score})[/green] - User {message.sender_id} is happy!")
            alerts.append(f"Action: Tagged for Sales Team")
            
        # Specific Intent Alerts
        if emotions.get('urgency', 0) > 0:
             alerts.append(f"[bold cyan]URGENT REQUEST DETECTED[/bold cyan]")

        return alerts
