import os
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
from ..ingestion.mock_loader import MockLoader
from ..agents.customer_agent import CustomerIntelligenceAgent
from .reporter import ReportGenerator

from dotenv import load_dotenv

load_dotenv()

# Configuration
TOKEN = os.getenv("TELEGRAM_TOKEN")

# Initialize System Components
agent = CustomerIntelligenceAgent()
loader = MockLoader(count=15) # Fetch last 15 messages for a quick report
reporter = ReportGenerator()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🦅 **Sentinel Online**\n"
        "I am your Customer Intelligence Engine.\n\n"
        "Commands:\n"
        "/status - Check live customer sentiment & risk\n"
        "/check - Analyze a specific text message"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    status_msg = await update.message.reply_text("🔄 Scanning data sources (WhatsApp, Reviews, Email)...")
    
    # 1. Fetch fresh data (Simulation)
    messages = loader.load()
    
    # 2. Process
    results = [agent.process_message(msg) for msg in messages]
    
    # 3. Generate Report
    report_text = reporter.generate_report(results)
    
    await status_msg.edit_text(report_text, parse_mode='Markdown')

async def analyze_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Treat user input as a customer message to analyze
    from ..ingestion.models import Message
    from datetime import datetime
    
    user_text = update.message.text
    
    # Create a dummy message object
    dummy_msg = Message(
        id="telegram_direct",
        source="telegram_admin",
        content=user_text,
        timestamp=datetime.now(),
        sender_id=update.effective_user.first_name,
        metadata={}
    )
    
    result = agent.process_message(dummy_msg)
    
    # Format a mini analysis
    response = (
        f"🧐 **Analysis Result**\n"
        f"Sentiment: {result['sentiment']['label']} ({result['sentiment']['score']:.2f})\n"
        f"Risk Score: {result['churn_risk']}\n"
        f"Emotions: {', '.join([k for k,v in result['emotions'].items() if v > 0])}"
    )
    
    await update.message.reply_text(response)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), analyze_text))

    print(f"Bot is polling... (Username: @Sentiment0_Bot)")
    app.run_polling()

if __name__ == "__main__":
    main()
