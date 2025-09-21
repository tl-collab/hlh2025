
import requests
from datetime import datetime, timezone

REDSTONE_PRICE_URL = "https://api.redstone.finance/prices"

def get_eth_price(symbol="ETH", provider=None):
    """
    params = {
        "symbol": "ETH",
        "provider": provider  #"redstone" or leave None to let API choose default/aggregated
    }
    params = {k: v for k, v in params.items() if v is not None}
    """
    params = {"symbol": symbol}
    if provider!=None:
        params['provider'] = str(provider)

    r = requests.get(REDSTONE_PRICE_URL, params=params, timeout=10)
    data = r.json()
    if not isinstance(data, list) or len(data) == 0:
        return None

    entry = data[0]
    # Typical fields: symbol, value, timestamp, provider, permawebTx, source, version
    price = entry.get("value")
    ts_ms = entry.get("timestamp")
    symbol = entry.get("symbol", "ETH")
    provider_used = entry.get("provider")

    if price is None or ts_ms is None:
        return None

    ts = datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc)
    return {
        "symbol": symbol,
        "price": float(price),
        "timestamp": ts,
        "provider": provider_used
    }

