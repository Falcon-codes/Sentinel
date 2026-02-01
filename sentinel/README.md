# 🦅 Sentinel: Customer Sentiment Intelligence Engine

**A Multi-Channel NLP System for Real-Time Risk & Opportunity Detection.**

> *"One system talks. The other understands."*

Sentinel is an intelligent backend engine designed to ingest customer feedback from multiple disparate sources (WhatsApp, Email, Google Reviews), analyze it using Natural Language Processing (NLP), and automatically trigger business actions based on Sentiment, Emotion, and Intent.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9+-yellow.svg)
![NLP](https://img.shields.io/badge/NLP-TextBlob%20%7C%20Spacy-green.svg)

---

## 🚀 Key Features

*   **Multi-Source Ingestion**:
    *   🔌 **Google Business Profile**: Ingests reviews via JSON exports.
    *   📂 **CSV/Excel Integration**: Universal loader for legacy data exports.
    *   💬 **WhatsApp/Chat Stream**: Handles real-time chat logs (with Mock Generator).
*   **Advanced Text Processing**:
    *   🇳🇬 **Localized Normalization**: Custom mapping for Nigerian slang/Pidgin (e.g., handles "Abeg", "Wahala").
    *   🧼 **Cleaners**: Automated noise reduction and tokenization.
*   **Intelligence Engine**:
    *   🧠 **Sentiment Analysis**: Real-time Positive/Neutral/Negative classification.
    *   ❤️ **Emotion Scoring**: Measures Anger, Frustration, Satisfaction, and Urgency.
*   **Business Logic Layer**:
    *   📉 **Churn Risk Calculator**: Identifies unhappy users *before* they leave (Risk Score 0-100).
    *   💰 **Upsell Opportunity Spotter**: Flags happy high-intent users for sales teams.

## 🛠️ Tech Stack

*   **Language**: Python 3.10+
*   **NLP**: TextBlob (VADER), RegEx
*   **Data Engineering**: Pandas, JSON
*   **CLI/UI**: Rich (Terminal Dashboard)
*   **Architecture**: Modular Object-Oriented Design (Loaders -> Processors -> Agents -> Notifiers)

## ⚡ Quick Start

### 1. Installation
```bash
git clone https://github.com/yourusername/sentinel.git
cd sentinel
pip install -r requirements.txt
python -m textblob.download_corpora lite
```

### 2. Run the Engine
The engine includes a **Simulation Mode** that generates realistic customer traffic mixed with sample CSV/Google data.

```bash
python -m sentinel.main
```

You will see the **Real-Time Intelligence Stream**:

```text
Sentinel: Real-Time Customer Intelligence Stream
┏━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ Timestamp    ┃ Source ┃ Message           ┃ Sentiment  ┃ Risk  ┃ Actions  ┃
┡━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━┩
│ 10:15:23     │ WA     │ I de cancel...    │ Negative   │ 100   │ ALERT!!  │
│ 10:16:01     │ Google │ Best app ever...  │ Positive   │ 0     │ Tag Sale │
└──────────────┴────────┴───────────────────┴────────────┴───────┴──────────┘
```

## 🏗️ Architecture

```mermaid
graph LR
    A[WhatsApp] --> D[Ingestion Layer]
    B[Google Reviews] --> D
    C[Email CSV] --> D
    D --> E[NLP Pipeline]
    E --> F[Intelligence Engine]
    F --> G[Risk & Scoring]
    G --> H{Action Engine}
    H -->|High Risk| I[Slack Alert]
    H -->|Opportunity| J[CRM Tagging]
```

## 🔮 Future Roadmap
*   Migrate Sentiment Model to **HuggingFace BERT** (Transformer-based).
*   Add **FastAPI** interface for webhook integration.
*   Connect directly to **Twilio API** for live WhatsApp processing.
