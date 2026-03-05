def buy_signal(df):

    last = df.iloc[-1]

    rsi = last["RSI"]
    ema = last["EMA200"]
    price = last["close"]
    macd = last["MACD"]
    macd_signal = last["MACD_SIGNAL"]

    cond1 = rsi < 35
    cond2 = price > ema
    cond3 = macd > macd_signal

    return cond1 and cond2 and cond3