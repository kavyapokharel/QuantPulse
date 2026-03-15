import pandas as pd
import pandas_ta as ta
import time
from alpaca_trade_api.rest import REST

# API CONFIGURATION

API_KEY = "YOUR_ALPACA_API_KEY"
API_SECRET = "YOUR_ALPACA_SECRET_KEY"
BASE_URL = "https://paper-api.alpaca.markets"

api = REST(API_KEY, API_SECRET, BASE_URL)

# Stock symbol (placeholder)
SYMBOL = "NVDA"

# DATA FUNCTION

def get_data():

    bars = api.get_bars(
        SYMBOL,
        timeframe="5Min",
        limit=200
    ).df

    df = bars.copy()

    # Technical Indicators
    df["SMA"] = ta.sma(df["close"], length=20)
    df["EMA"] = ta.ema(df["close"], length=10)
    df["ATR"] = ta.atr(df["high"], df["low"], df["close"], length=14)
    df["RSI"] = ta.rsi(df["close"], length=14)

    return df

# TRADING LOGIC

def trade_logic():

    df = get_data()

    latest = df.iloc[-1]

    ema = latest["EMA"]
    sma = latest["SMA"]
    rsi = latest["RSI"]
    atr = latest["ATR"]
    price = latest["close"]

    print(f"Price: {price}")
    print(f"EMA: {ema} | SMA: {sma} | RSI: {rsi}")

    try:

        # Check existing positions
        positions = api.list_positions()
        has_position = any(p.symbol == SYMBOL for p in positions)

        # BUY CONDITION
        if ema > sma and rsi < 70 and not has_position:

            print("BUY SIGNAL")

            api.submit_order(
                symbol=SYMBOL,
                qty=1,
                side="buy",
                type="market",
                time_in_force="gtc"
            )

        # SELL CONDITION
        elif ema < sma and has_position:

            print("SELL SIGNAL")

            api.submit_order(
                symbol=SYMBOL,
                qty=1,
                side="sell",
                type="market",
                time_in_force="gtc"
            )

        else:

            print("No trade")

    except Exception as e:

        print("Error:", e)


# BOT LOOP

def run_bot():

    print("Trading bot started...")

    while True:

        trade_logic()

        print("Waiting 5 minutes...\n")

        time.sleep(300)


# START BOT

if __name__ == "__main__":

    run_bot()