
import requests
from datetime import datetime, timezone

BTC_USD_PRICE_FEED_ID = "e62df6c8b4a85fe1a67db44dc12de5db330f7ac66b72dc658afedf0f4a415b43"

# Pyth REST endpoint for current prices (mainnet)
PYTH_PRICE_URL = "https://hermes.pyth.network/v2/updates/price/latest"

def get_eth_price_pyth(confidence: bool = True) -> dict:
    params = {
        "ids[]": ETH_USD_PRICE_FEED_ID
    }

    r = requests.get(PYTH_PRICE_URL, params=params, timeout=10)
    payload = r.json()

    if "parsed" not in payload or not payload["parsed"]:
        return None

    item = payload["parsed"][0]
    price_obj = item.get("price") or {}
    price = float(price_obj.get("price"))
    conf_val = float(price_obj.get("conf"))
    expo = price_obj.get("expo")
    publish_time = price_obj.get("publish_time")

    if price is None or expo is None or publish_time is None:
        return None

    price_float = price * (10 ** expo)
    conf_float = conf_val * (10 ** expo) if (confidence and conf_val is not None) else None

    ts = datetime.fromtimestamp(publish_time, tz=timezone.utc)

    result = {
        "symbol": "ETH/USD",
        "price": price,
        "exponent": expo,
        "price_float": price_float,
        "confidence": conf_val,
        "conf_float": conf_float,
        "publish_time": ts,
        "feed_id": item.get("id"),
        "ema_price_float": None
    }
    ema_obj = item.get("ema_price")
    if isinstance(ema_obj, dict) and "price" in ema_obj and "expo" in ema_obj:
        result["ema_price_float"] = float(ema_obj["price"]) * (10 ** ema_obj["expo"])
    return result
