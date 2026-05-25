"""
Data fetcher — pulls live crypto data from CoinGecko free API
"""
import urllib.request
import json
import time
from typing import Optional


def fetch_coin_data(coin_id: str) -> Optional[dict]:
    """
    Fetch live price, volume, market cap, and 24h change for a coin.
    Uses CoinGecko free API (no key required).
    """
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}?localization=false&tickers=false&community_data=false&developer_data=false&sparkline=false"
    
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read())
        
        market_data = data.get("market_data", {})
        
        return {
            "id": coin_id,
            "symbol": data.get("symbol", "").upper(),
            "name": data.get("name", coin_id),
            "price_usd": market_data.get("current_price", {}).get("usd"),
            "price_change_24h": market_data.get("price_change_percentage_24h"),
            "market_cap_usd": market_data.get("market_cap", {}).get("usd"),
            "volume_24h_usd": market_data.get("total_volume", {}).get("usd"),
            "high_24h": market_data.get("high_24h", {}).get("usd"),
            "low_24h": market_data.get("low_24h", {}).get("usd"),
            "circulating_supply": market_data.get("circulating_supply"),
            "total_supply": market_data.get("total_supply"),
        }
    except Exception as e:
        return {"id": coin_id, "error": str(e)}


def format_coin_for_prompt(coin: dict) -> str:
    """Format coin data nicely for MiMo reasoning prompt."""
    if "error" in coin:
        return f"[{coin['id'].upper()}] Error: {coin['error']}"
    
    def fmt(val, prefix="$", suffix=""):
        if val is None:
            return "N/A"
        if isinstance(val, float):
            if abs(val) >= 1_000_000_000:
                return f"{prefix}{val/1e9:.2f}B{suffix}"
            elif abs(val) >= 1_000_000:
                return f"{prefix}{val/1e6:.2f}M{suffix}"
            elif abs(val) >= 1_000:
                return f"{prefix}{val:,.2f}{suffix}"
            elif abs(val) < 0.01:
                return f"{prefix}{val:.6f}{suffix}"
            return f"{prefix}{val:,.2f}{suffix}"
        return f"{prefix}{val}{suffix}"
    
    change = coin.get("price_change_24h")
    change_str = f"{change:+.2f}%" if change is not None else "N/A"
    
    return (
        f"- **{coin['name']} ({coin['symbol']})**\n"
        f"  Price: {fmt(coin['price_usd'])}\n"
        f"  24h Change: {change_str}\n"
        f"  Volume (24h): {fmt(coin['volume_24h_usd'])}\n"
        f"  Market Cap: {fmt(coin['market_cap_usd'])}\n"
        f"  24h Range: {fmt(coin['low_24h'])} - {fmt(coin['high_24h'])}"
    )


if __name__ == "__main__":
    # Quick test
    coin = fetch_coin_data("bitcoin")
    print(format_coin_for_prompt(coin))
