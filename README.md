# QuantPulse

---

## Overview

QuantPulse is a Python-based algorithmic trading bot designed to analyze stock market trends and automate trading decisions using quantitative technical indicators. The system retrieves real-time market data through the Alpaca trading API, calculates indicators such as **Simple Moving Average (SMA)**, **Exponential Moving Average (EMA)**, **Average True Range (ATR)**, and **Relative Strength Index (RSI)**, and executes trades when predefined conditions are met.

The project demonstrates how systematic trading strategies can be implemented programmatically to monitor market trends and respond to momentum signals.

Although the bot currently tracks **NVIDIA (NVDA)** as a placeholder stock, the architecture allows easy replacement of the ticker symbol to track other companies, including future AI-sector IPOs.

---

## Features

* Automated stock market data retrieval
* Real-time technical indicator calculations
* Trend-following trading strategy
* Automated buy and sell order execution
* Continuous monitoring loop
* Modular code structure for easy expansion

---

## Trading Strategy

The bot uses a simple trend-based strategy derived from common technical indicators.

### Indicators Used

**Simple Moving Average (SMA)**
Represents the broader market trend by smoothing historical price data.

**Exponential Moving Average (EMA)**
Places greater weight on recent prices and reacts faster to trend changes.

**Average True Range (ATR)**
Measures volatility in the market.

**Relative Strength Index (RSI)**
Indicates whether a stock is potentially overbought or oversold.

---

### Trading Conditions

**Buy Signal**

* EMA is greater than SMA
* RSI is below 70
* No open position currently exists

**Sell Signal**

* EMA falls below SMA
* An open position exists

---

## Technologies Used

* Python
* Pandas
* pandas_ta (technical analysis indicators)
* Alpaca Trading API

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/quantsentinel.git
cd quantsentinel
```

### 2. Install Dependencies

```bash
pip install pandas pandas_ta alpaca-trade-api
```

---

## Configuration

Create an account on **Alpaca** to obtain API credentials.

Replace the placeholders in the script with your keys:

```python
API_KEY = "YOUR_ALPACA_API_KEY"
API_SECRET = "YOUR_ALPACA_SECRET_KEY"
BASE_URL = "https://paper-api.alpaca.markets"
```

Using Alpaca’s **paper trading environment** is recommended while testing the bot.

---

## Running the Bot

Start the program with:

```bash
python trading_bot.py
```

Once started, the bot will:

1. Retrieve recent market price data
2. Calculate technical indicators
3. Evaluate buy or sell conditions
4. Execute trades if conditions are satisfied
5. Wait five minutes before repeating the process

---

## Future Improvements

Possible enhancements for the project include:

* Historical backtesting system
* Multi-stock scanning
* Machine learning price prediction
* Risk management and stop-loss automation
* Trade logging and performance analytics
* Real-time alerts via Discord or email

---

## Disclaimer

This project is intended for **educational and experimental purposes only**.
Algorithmic trading involves financial risk, and strategies should always be thoroughly tested using paper trading before being deployed with real capital.

---

## License

This project is released under the **MIT License**.
