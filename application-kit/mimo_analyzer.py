"""
MiMo Analyzer — sends crypto data to Xiaomi MiMo reasoning model for analysis
Uses OpenAI-compatible API format
"""
import json
import urllib.request
from datetime import datetime
from typing import Optional


def analyze_with_mimo(
    coin_data_str: str,
    api_key: str,
    model: str = "mimo-v2.5-pro",
    base_url: str = "https://api.xiaomimimo.com/v1",
) -> Optional[str]:
    """
    Send coin data to MiMo reasoning model for analysis.
    Returns the analysis text.
    
    Args:
        coin_data_str: Formatted coin data string
        api_key: MiMo API key
        model: Model name (default: mimo-v2.5-pro)
        base_url: API base URL
    """
    today = datetime.now().strftime("%A, %B %d, %Y")
    
    prompt = f"""You are MiMo, a professional crypto market analyst AI developed by Xiaomi.
Today is {today}. Your knowledge cutoff is December 2024.

Analyze the following cryptocurrency data and provide:

1. **Market Overview** — Summarize current price action and key metrics
2. **Technical Analysis** — Identify support/resistance levels, trends, patterns
3. **Sentiment Assessment** — Bullish/Bearish/Neutral with confidence percentage
4. **Key Levels** — Important price levels to watch
5. **Risk Assessment** — Low/Medium/High risk level
6. **Actionable Signal** — Clear actionable insight (BUY/SELL/HOLD bias)
7. **Reasoning** — Step-by-step reasoning behind your analysis

Format your response clearly with emoji markers. Be concise but thorough.

DATA TO ANALYZE:
{coin_data_str}"""
    
    payload = json.dumps({
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": f"You are MiMo, an AI assistant developed by Xiaomi. Today is {today}. Your knowledge cutoff is December 2024."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_completion_tokens": 2048,
        "temperature": 0.7,
        "top_p": 0.95,
        "stream": False,
    }).encode("utf-8")
    
    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=payload,
        headers={
            "api-key": api_key,
            "Content-Type": "application/json",
            "User-Agent": "MiMoCryptoSignal/1.0",
        },
        method="POST",
    )
    
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            result = json.loads(resp.read())
        
        choice = result.get("choices", [{}])[0]
        analysis = choice.get("message", {}).get("content", "")
        reasoning = choice.get("message", {}).get("reasoning_content", "")
        
        return analysis, reasoning
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        return f"[❌ HTTP {e.code}] MiMo API Error: {body}", None
    except Exception as e:
        return f"[❌ Error] {str(e)}", None


def format_telegram_message(coin_data: dict, analysis: str, reasoning: Optional[str] = None) -> str:
    """Format the full message for Telegram delivery."""
    symbol = coin_data.get("symbol", "???")
    name = coin_data.get("name", symbol)
    
    msg = f"🔥 **MIMO SIGNAL — {name} ({symbol})**\n"
    msg += f"🕐 {datetime.now().strftime('%H:%M UTC')}\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
    
    # Coin data summary
    price = coin_data.get("price_usd")
    change = coin_data.get("price_change_24h")
    
    if price:
        msg += f"💰 **Price:** ${price:,.2f}\n"
    if change is not None:
        arrow = "🟢" if change > 0 else "🔴"
        msg += f"{arrow} **24h Change:** {change:+.2f}%\n"
    
    volume = coin_data.get("volume_24h_usd")
    if volume:
        if volume >= 1e9:
            msg += f"💹 **Volume:** ${volume/1e9:.2f}B\n"
        else:
            msg += f"💹 **Volume:** ${volume/1e6:.2f}M\n"
    
    msg += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
    
    # MiMo analysis
    msg += f"🧠 **MiMo Analysis:**\n{analysis}\n"
    
    # Reasoning (hidden behind spoiler for brevity)
    if reasoning:
        # Truncate reasoning if too long
        if len(reasoning) > 500:
            reasoning = reasoning[:497] + "..."
        msg += f"\n||💭 Reasoning: {reasoning}||\n"
    
    msg += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"⚡ Powered by Xiaomi MiMo ({MIMO_MODEL})"
    
    return msg


# Will be set at runtime
MIMO_MODEL = "mimo-v2.5-pro"


if __name__ == "__main__":
    # Test with sample data
    test_data = (
        "- **Bitcoin (BTC)**\n"
        "  Price: $83,421.00\n"
        "  24h Change: +2.34%\n"
        "  Volume (24h): $28.5B\n"
        "  Market Cap: $1.65T\n"
        "  24h Range: $81,200.00 - $84,100.00"
    )
    
    # Note: this will fail without a real API key
    # Only runs with valid config
    try:
        from config import MIMO_API_KEY
        if MIMO_API_KEY and "YOUR" not in MIMO_API_KEY:
            analysis, reasoning = analyze_with_mimo(test_data, MIMO_API_KEY)
            print("=== ANALYSIS ===")
            print(analysis)
            if reasoning:
                print("\n=== REASONING ===")
                print(reasoning)
        else:
            print("⚠️ Set MIMO_API_KEY in config.py first")
    except ImportError:
        print("⚠️ config.py not found — create it from config.py template")
