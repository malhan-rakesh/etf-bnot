from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "YOUR_TELEGRAM_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

capital = 10000
positions = {}

def send(msg):
    requests.get(f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={CHAT_ID}&text={msg}")

def qty(price):
    return int((capital * 0.25) / price)

@app.route('/webhook', methods=['POST'])
def webhook():

    data = request.json

    symbol = data['symbol']
    action = data['action']
    price = float(data['price'])

    if action == "buy":
        q = qty(price)
        positions[symbol] = price
        send(f"BUY {symbol} qty {q}")

    elif action == "sell" and symbol in positions:
        buy = positions[symbol]
        pnl = (price - buy)/buy * 100

        send(f"SELL {symbol} PnL {pnl:.2f}%")
        del positions[symbol]

    return {"status":"ok"}

app.run(host="0.0.0.0", port=5000)
