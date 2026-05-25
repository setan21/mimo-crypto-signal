#!/bin/bash
# MiMo Crypto Signal Analyzer — Setup Script
# Run this after getting your MiMo API key

set -e

echo "🚀 MiMo Crypto Signal Setup"
echo "=========================="

# Install deps
echo "[1/4] Installing dependencies..."
pip install openai 2>/dev/null | tail -1
pip install python-telegram-bot 2>/dev/null | tail -1 || true

# Edit config
echo "[2/4] Opening config.py for editing..."
echo "  → Set MIMO_API_KEY with your key from platform.xiaomimimo.com"
echo "  → Set TELEGRAM_BOT_TOKEN from @BotFather"
echo "  → Set TELEGRAM_CHAT_ID (your chat ID)"
echo ""

# Test data fetcher
echo "[3/4] Testing data fetcher..."
python3 /root/mimo-crypto-signal/data_fetcher.py

# Test analysis
echo "[4/4] Testing MiMo analysis..."
echo "  Run: cd /root/mimo-crypto-signal && python3 main.py"

echo ""
echo "✅ Setup complete!"
echo ""
echo "📋 Next steps:"
echo "  1. Edit config.py with your API keys"
echo "  2. Run: python3 main.py"
echo "  3. Setup cron: crontab -e  # Add 0 */6 * * * cd /root/mimo-crypto-signal && python3 main.py"
