import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

TIMEFRAME = os.getenv("TIMEFRAME","15m")

RISK_PERCENT = float(os.getenv("RISK_PERCENT",0.02))
TAKE_PROFIT = float(os.getenv("TAKE_PROFIT",0.03))
STOP_LOSS = float(os.getenv("STOP_LOSS",0.015))

PAIRS = [
    "BTC/USDT",
    "ETH/USDT",
    "SOL/USDT",
    "BNB/USDT",
    "XRP/USDT"
]