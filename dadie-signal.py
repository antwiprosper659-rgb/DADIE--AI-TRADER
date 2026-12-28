"""
DADIE AI TRADER
GBPUSD_otc signal engine
Price action only — no EMA or TMA.
"""

PAIR = "GBPUSD_otc"
TIMEFRAME = "1m"

def analyse_market(candles):
    if len(candles) < 20:
        return "WAIT", "Not enough candle data"

    previous = candles[-2]
    current = candles[-1]

    if current["close"] > previous["high"]:
        return "BUY", "Bullish candle breakout"

    if current["close"] < previous["low"]:
        return "SELL", "Bearish candle breakout"

    return "WAIT", "No confirmed breakout"

if __name__ == "__main__":
    print("DADIE AI TRADER started")
    print("Pair:", PAIR)
    print("Timeframe:", TIMEFRAME)
    print("Waiting for OTC candle data...")
