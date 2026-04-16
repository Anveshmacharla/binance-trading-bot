# Binance Futures Testnet Trading Bot

## 📌 Overview
This is a simple Python CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

---

## ⚙️ Setup

1. Clone the repository or download the folder

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root folder:
```
API_KEY=your_binance_testnet_api_key
API_SECRET=your_binance_testnet_secret_key
```

---

## ▶️ How to Run

### MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 71000
```

---

## 📊 Sample Output

### MARKET Order
```
=== ORDER SUCCESS ===
Order ID: 13040292224
Status: NEW
Executed Qty: 0.0000
Avg Price: 0.00
```

### LIMIT Order
```
=== ORDER SUCCESS ===
Order ID: 13040298176
Status: NEW
Executed Qty: 0.0000
Avg Price: 0.00
```

---

## 📝 Assumptions

- Only USDT-M Futures are supported
- Testnet environment is used
- No leverage or advanced order handling implemented

---

## 📂 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
```

---

## 📌 Notes

- All API requests and responses are logged in `trading_bot.log`
- Proper error handling and input validation are implemented
- Automatically fetches market price for LIMIT orders if not provided