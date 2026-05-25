# 🚀 MiMo AI Crypto Signal Analyzer

> AI-powered crypto market signal analyzer powered by **Xiaomi MiMo API** (mimo-v2.5-pro reasoning model)

## 📋 Overview

**MiMo Crypto Signal Analyzer** is a real-time AI agent that:

1. **Collects** live crypto market data (price, volume, market cap, 24h change)
2. **Analyzes** using Xiaomi MiMo's **mimo-v2.5-pro** reasoning model
3. **Generates** intelligent trading signals with reasoning breakdown
4. **Delivers** results via Telegram in real-time

## 🧠 Built With

| Component | Technology |
|-----------|------------|
| **AI Engine** | Xiaomi MiMo API (`mimo-v2.5-pro` reasoning model) |
| **Market Data** | CoinGecko Free API |
| **Delivery** | Telegram Bot |
| **Infrastructure** | Linux VPS, Cron Jobs |

## 🔧 Features

- ✅ Multi-coin monitoring (BTC, ETH, SOL, BNB, etc.)
- ✅ Technical analysis with MiMo reasoning
- ✅ Sentiment scoring (Bullish / Bearish / Neutral)
- ✅ Actionable signals with risk level
- ✅ Telegram delivery every N hours
- ✅ Fully automated (cron-based)

## 🏗 Architecture

```
[CoinGecko API] ──→ [Data Fetcher] ──→ [MiMo API (mimo-v2.5-pro)]
                                              │
                                              ▼
                                    [Signal Generator]
                                              │
                                              ▼
                                    [Telegram Bot] ──→ [User]
```

## 🚦 Getting Started

### 1. Prerequisites
- Python 3.10+
- Xiaomi MiMo API Key (free 100T token giveaway)
- Telegram bot token

### 2. Installation

```bash
pip install openai requests python-telegram-bot
```

### 3. Configuration

Edit `config.py`:

```python
MIMO_API_KEY = "your_mimo_api_key"     # From platform.xiaomimimo.com
TELEGRAM_BOT_TOKEN = "your_bot_token"   # From @BotFather on Telegram
TELEGRAM_CHAT_ID = "your_chat_id"       # Your Telegram chat ID
COINS = ["bitcoin", "ethereum", "solana", "binancecoin"]
```

### 4. Run

```bash
python3 main.py
```

### 5. Schedule (Cron)

```bash
# Run every 6 hours
0 */6 * * * cd /root/mimo-crypto-signal && python3 main.py
```

## 📊 Sample Output

```
🔥 MIMO SIGNAL — Bitcoin (BTC)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Price: $83,421.00
📊 24h Change: +2.34%
💹 Volume: $28.5B
🟢 Signal: BULLISH (Confidence: 78%)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🧠 MI Mo Reasoning:
  • BTC di support zone $82k setelah breakout dari range $79-81k
  • Volume meningkat 34% dalam 24 jam — indikasi akumulasi
  • RSI di 58 — masih ruang upside
  • Resistance selanjutnya: $85,200
  ⚠️ Risk: Medium — waspada profit taking di atas $85k
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## 📈 For Xiaomi MiMo Reviewers

This project demonstrates the power of MiMo's reasoning model applied to real-world financial analysis. It showcases:

- **Real-time reasoning** — MiMo processes live market data and generates context-aware analysis
- **Multi-step reasoning** — evaluating price action, volume patterns, and risk factors simultaneously
- **Practical integration** — OpenAI-compatible API makes integration seamless

**Live demo:** Telegram bot running 24/7 on VPS infrastructure.
