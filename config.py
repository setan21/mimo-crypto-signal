"""
MiMo AI Crypto Signal Analyzer
Powered by Xiaomi MiMo API (mimo-v2.5-pro reasoning model)
"""

# ⚠️ EDIT THIS FILE with your actual API keys
# After getting approved for MiMo 100T giveaway

MIMO_API_KEY = "YOUR_MIMO_API_KEY_HERE"       # From platform.xiaomimimo.com
MIMO_BASE_URL = "https://api.xiaomimimo.com/v1"
MIMO_MODEL = "mimo-v2.5-pro"                   # Reasoning model

# Telegram config (create bot from @BotFather on Telegram)
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID_HERE"

# Coins to monitor
COINS = [
    "bitcoin",
    "ethereum",
    "solana",
    "binancecoin",
]

# Analysis schedule (hours between runs)
ANALYSIS_INTERVAL_HOURS = 6
