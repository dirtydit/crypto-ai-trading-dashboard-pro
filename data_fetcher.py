import pandas as pd

def fetch_ohlcv(exchange, pair, timeframe):
    data = exchange.fetch_ohlcv(pair, timeframe, limit=300)
    df = pd.DataFrame(
        data,
        columns=["timestamp","open","high","low","close","volume"]
    )
    return df