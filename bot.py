import ccxt
import time

from config import *
from data_fetcher import fetch_ohlcv
from indicators import apply_indicators
from strategy import buy_signal
from risk_manager import position_size
from ml_model import SimpleMLModel
from logger_setup import logger

exchange = ccxt.binance({
    "apiKey": API_KEY,
    "secret": API_SECRET,
    "enableRateLimit": True
})

ml = SimpleMLModel()

def trade_pair(pair):

    df = fetch_ohlcv(exchange, pair, TIMEFRAME)

    df = apply_indicators(df)

    ml.train(df)

    ai_prediction = ml.predict(df)

    price = df.iloc[-1]["close"]

    balance = exchange.fetch_balance()["USDT"]["free"]

    if buy_signal(df) and ai_prediction == 1:

        amount = position_size(balance, price)

        logger.info(f"BUY {pair}")

        exchange.create_market_buy_order(pair, amount)

        entry = price

        tp = entry * (1 + TAKE_PROFIT)

        sl = entry * (1 - STOP_LOSS)

        while True:

            ticker = exchange.fetch_ticker(pair)

            current = ticker["last"]

            if current >= tp:

                logger.info(f"TP HIT {pair}")

                exchange.create_market_sell_order(pair, amount)

                break

            if current <= sl:

                logger.info(f"SL HIT {pair}")

                exchange.create_market_sell_order(pair, amount)

                break

            time.sleep(10)


def run():

    while True:

        for pair in PAIRS:

            try:

                trade_pair(pair)

            except Exception as e:

                logger.error(e)

        time.sleep(60)


if __name__ == "__main__":
    run()