# Binance Futures Testnet Trading Bot (Python)

## Overview

This project is a simplified Python trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).  
It is built with a clean modular structure, command-line interface, logging, validation, and proper error handling.

This project was created as part of a Python Developer assignment task.

---

## Setup

### 1. Create Binance Futures Testnet API Keys
- Register on Binance Futures Testnet
- Generate Demo Trading API keys
- Enable Futures trading permission

### 2. Create `.env` file in project root

API_KEY=your_key
API_SECRET=your_secret
Do not upload this file to GitHub.

### 3. Install dependencies

pip install -r requirements.txt

---

## Run Examples

Run commands from the project root folder.

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.002

### Limit Order


---

## Features

- Place Market and Limit orders
- Supports BUY and SELL sides
- Binance Futures Testnet integration
- CLI input using argparse
- Structured modular code (client, orders, validators, logging)
- Input validation
- Logging to `bot.log`
- Exception and API error handling
- Clear console output

---

## Project Structure

trading_bot/
├── bot/
│ ├── client.py
│ ├── orders.py
│ ├── validators.py
│ └── logging_config.py
├── cli.py
├── requirements.txt
├── README.md
├── bot.log


---

## Logging

All API requests, responses, and errors are saved in:


Includes both successful orders and failed attempts.

---

## Validation Rules

- LIMIT orders require price
- Symbol, side, type, quantity are required inputs
- Only MARKET and LIMIT order types supported

---

## Assumptions

- Uses Binance Futures Testnet only
- Minimum notional value must be ≥ 100 USDT per order
- Testnet LIMIT orders may sometimes fail due to server instability — such failures are logged

---

## Submission Contents

- Source code
- README.md
- requirements.txt
- bot.log (market + limit order logs)

---

## Author

Python Trading Bot — Assignment Submission
