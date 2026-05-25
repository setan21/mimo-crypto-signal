#!/usr/bin/env python3
"""
MiMo Crypto Signal Analyzer — Main Entry Point
Fetches crypto data → Sends to MiMo for reasoning → Outputs analysis
"""
import os
import sys
import json
from datetime import datetime

from data_fetcher import fetch_coin_data, format_coin_for_prompt
from mimo_analyzer import analyze_with_mimo, format_telegram_message
from config import MIMO_API_KEY, MIMO_BASE_URL, MIMO_MODEL, COINS, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID


def send_telegram(message: str, bot_token: str, chat_id: str) -> bool:
    """Send message via Telegram Bot API."""
    import urllib.request
    
    payload = json.dumps({
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown",
        "disable_web_page_preview": True,
    }).encode("utf-8")
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    try:
        req = urllib.request.Request(
            url, data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read()).get("ok", False)
    except Exception as e:
        print(f"[❌] Telegram send error: {e}")
        return False


def main():
    print(f"🚀 MiMo Crypto Signal Analyzer — {datetime.now().isoformat()}")
    print(f"📡 Monitoring: {', '.join(COINS)}\n")
    
    # Check if MiMo API key is configured
    if not MIMO_API_KEY or "YOUR" in MIMO_API_KEY:
        print("⚠️  MIMO_API_KEY not configured yet!")
        print("  1. Register at https://platform.xiaomimimo.com")
        print("  2. Get API key from Console → API Keys")
        print("  3. Set MIMO_API_KEY in config.py")
        sys.exit(1)
    
    # Check if Telegram is configured
    telegram_enabled = bool(TELEGRAM_BOT_TOKEN and "YOUR" not in TELEGRAM_BOT_TOKEN)
    if not telegram_enabled:
        print("ℹ️  Telegram not configured — output will be printed to console only\n")
    
    results = []
    
    for coin_id in COINS:
        print(f"\n{'='*50}")
        print(f"🔍 Analyzing: {coin_id}...")
        print(f"{'='*50}")
        
        # Step 1: Fetch data
        print("  📥 Fetching market data...")
        coin_data = fetch_coin_data(coin_id)
        
        if "error" in coin_data:
            print(f"  ❌ Error: {coin_data['error']}")
            results.append((coin_id, None, None))
            continue
        
        coin_str = format_coin_for_prompt(coin_data)
        print(f"  ✅ Data fetched")
        print(f"\n  {coin_str}\n")
        
        # Step 2: MiMo analysis
        print("  🧠 Sending to MiMo reasoning model...")
        analysis, reasoning = analyze_with_mimo(
            coin_str,
            MIMO_API_KEY,
            model=MIMO_MODEL,
            base_url=MIMO_BASE_URL,
        )
        
        if analysis and not analysis.startswith("[❌"):
            print(f"  ✅ Analysis received")
            print(f"\n  🧠 **MiMo Analysis:**\n  {analysis}\n")
            
            if reasoning:
                print(f"  💭 **Reasoning:**\n  {reasoning}\n")
        else:
            print(f"  {analysis}")
        
        results.append((coin_id, analysis, reasoning, coin_data))
    
    # Step 3: Send all results via Telegram
    if telegram_enabled:
        print(f"\n{'='*50}")
        print("📨 Sending to Telegram...")
        
        for coin_id, analysis, reasoning, coin_data in results:
            if analysis and coin_data and not analysis.startswith("[❌"):
                msg = format_telegram_message(coin_data, analysis, reasoning)
                ok = send_telegram(msg, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)
                status = "✅" if ok else "❌"
                print(f"  {status} {coin_id.upper()} sent to Telegram")
        
        print("📨 Done!")
    
    # Also save to file for review
    output_path = os.path.join(os.path.dirname(__file__), "output", f"analysis_{datetime.now().strftime('%Y%m%d_%H%M')}.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, "w") as f:
        f.write(f"MiMo Crypto Signal Analysis — {datetime.now().isoformat()}\n")
        f.write(f"{'='*60}\n\n")
        
        for coin_id, analysis, reasoning, coin_data in results:
            if analysis and coin_data:
                f.write(format_telegram_message(coin_data, analysis, reasoning))
                f.write(f"\n\n{'='*60}\n\n")
    
    print(f"\n📁 Output saved to: {output_path}")
    print(f"\n✅ Analysis complete!")


if __name__ == "__main__":
    main()
