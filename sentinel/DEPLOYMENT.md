# 🚀 Deployment Guide: Sentinel Intelligence Engine

This section explains how to "plug" Sentinel into a real business environment.

## 1. Technical Deployment (Where it lives)

Verified Platforms:
- **Render** (easiest for background workers)
- **DigitalOcean Droplet** ($5/mo)
- **AWS EC2** (t2.micro)

### Steps to Deploy (Example: Render)
1. Fork this repo.
2. Create a new **Background Worker** on Render.
3. Set Build Command: `pip install -r sentinel/requirements.txt`
4. Set Start Command: `python -m sentinel.src.interfaces.telegram_bot`
5. Add Environment Variable:
   - `TELEGRAM_TOKEN`: `your_token_here`

## 2. Business Integration (How it gets data)

### Option A: The "Passive" Listener (Current)
- Sentinel connects to APIs (Google My Business, Twitter API, IMAP Email).
- It runs on a schedule (every 10 minutes), fetches new messages, and pushes alerts to Telegram.

### Option B: The "Active" Webhook (Real-Time)
- For **WhatsApp Business API** or **Meta**, you set a "Webhook URL" in the Meta Developer Portal.
- Point it to Sentinel's API endpoint (e.g., `https://sentinel-api.com/webhook`).
- Sentinel processes the message instantly and pings your Support Team via Slack/Telegram if Risk > 80.

## 3. Configuration
Create a `.env` file in the root directory:

```env
TELEGRAM_TOKEN=8472213083:AAHGJKlBC61FPkbkcG0Zc6746n4Ritx_y9E
GOOGLE_API_KEY=...
WHATSAPP_SECRET=...
```
