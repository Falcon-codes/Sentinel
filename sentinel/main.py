import time
import os
from rich.console import Console
from rich.table import Table
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel

from sentinel.src.ingestion.mock_loader import MockLoader
from sentinel.src.ingestion.google_loader import GoogleBusinessLoader
from sentinel.src.ingestion.csv_loader import ReviewCSVLoader
from sentinel.src.agents.customer_agent import CustomerIntelligenceAgent

console = Console()

def generate_table(results):
    table = Table(title="Sentinel: Real-Time Customer Intelligence Stream")
    
    table.add_column("Timestamp", style="dim", width=12)
    table.add_column("Source", width=12, style="bold cyan")
    table.add_column("User", width=15)
    table.add_column("Message", width=40)
    table.add_column("Sentiment", justify="center")
    table.add_column("Risk", justify="right")
    table.add_column("Actions/Alerts", style="bold")

    for res in results[-12:]: # Show last 12
        msg = res['original_message']
        sentiment = res['sentiment']
        risk = res['churn_risk']
        
        # Colorize Sentiment
        sent_color = "green" if sentiment['label'] == 'Positive' else "red" if sentiment['label'] == 'Negative' else "white"
        sent_text = f"[{sent_color}]{sentiment['label'][0:3]} ({sentiment['score']:.2f})[/{sent_color}]"
        
        # Colorize Risk
        risk_color = "red" if risk > 50 else "yellow" if risk > 20 else "green"
        risk_text = f"[{risk_color}]{risk:.0f}[/{risk_color}]"
        
        # Shortcut source name
        source = msg.source.replace("google_review", "Google").replace("whatsapp", "WA").replace("csv_import", "CSV")

        # Format Alerts
        alerts = "\n".join(res['alerts']) if res['alerts'] else "-"
        # Truncate alerts for table view
        if len(alerts) > 40:
             alerts = "ACT: " + alerts.split('\n')[1].replace('Action: ', '')
        elif "CRITICAL" in alerts:
             alerts = "[blink]CRITICAL RISK![/blink]"
        
        table.add_row(
            msg.timestamp.strftime("%H:%M:%S"),
            source,
            msg.sender_id[:14],
            f"{msg.content[:37]}...",
            sent_text,
            risk_text,
            alerts
        )
    return table

def main():
    # 1. Initialize Loaders
    base_path = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_path, 'data')
    
    google_loader = GoogleBusinessLoader(os.path.join(data_path, 'sample_google.json'))
    csv_loader = ReviewCSVLoader(os.path.join(data_path, 'sample_reviews.csv'))
    mock_loader = MockLoader(count=100) # Infinite-ish stream
    
    agent = CustomerIntelligenceAgent()
    
    results = []
    
    console.print(Panel.fit("[bold blue]Starting Sentinel System...[/bold blue]\nLoading Backlog Data..."))
    
    # 2. Process Static Data First (Backlog)
    backlog = []
    backlog.extend(google_loader.load())
    backlog.extend(csv_loader.load())
    
    # Sort backlog by time for realism
    backlog.sort(key=lambda x: x.timestamp)
    
    with Live(generate_table(results), refresh_per_second=4, console=console) as live:
        # Show backlog processing fast
        for msg in backlog:
            result = agent.process_message(msg)
            results.append(result)
            live.update(generate_table(results))
            time.sleep(0.1) # Fast forward through backlog

        # 3. Process Live Stream
        console.print("[dim]Backlog processed. Listening for live events...[/dim]")
        
        while True:
            # Simulate receiving messages one by one
            messages = mock_loader.load() # Get a batch
            for msg in messages:
                result = agent.process_message(msg)
                results.append(result)
                
                live.update(generate_table(results))
                time.sleep(1.5) # Simulate processing time/stream gap

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("[bold red]System Stopped.[/bold red]")
