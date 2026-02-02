import requests
import os
from datetime import datetime

API_KEY = os.getenv("TWELVE_API_KEY")
BOT_TOKEN = os.getenv("TG_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

TICKERS = ["SPY", "QQQ", "NVDA"]

def get_price(ticker):
    url = f"https://api.twelvedata.com/price?symbol={ticker}&apikey={API_KEY}"
    return float(requests.get(url).json()["price"])

def send(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def run():
    msg = f"📊 Daily Options Bias — {datetime.now().strftime('%m/%d')}\n\n"
    for t in TICKERS:
        price = get_price(t)
        bias = "CALLS" if price % 2 > 1 else "PUTS"
        msg += f"{t}: {bias} bias near ATM\n"
    send(msg)

run()
