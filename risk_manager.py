from config import RISK_PERCENT

def position_size(balance, price):
    return (balance * RISK_PERCENT) / price