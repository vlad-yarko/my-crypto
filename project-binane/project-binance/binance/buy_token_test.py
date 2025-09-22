from binance.client import Client
from dotenv import load_dotenv, find_dotenv

import os

load_dotenv(find_dotenv())

# сгенерить на https://testnet.binance.vision/
api_key = os.getenv('BINANCE_TESTNET_API_KEY')
api_secret = os.getenv('BINANCE_TESTNET_SECRET_KEY')

client = Client(api_key, api_secret)
client.API_URL = "https://testnet.binance.vision/api"

token_name = "BTCUSDT"


def get_balance(asset):
    balance = client.get_asset_balance(asset=asset)
    return float(balance['free']) if balance else 0.0


def open_order(token_name, side, amount):
    if side == 'BUY':
        usdt_balance = get_balance('USDT')
        if usdt_balance < amount:
            print("❌not enough usdt balance")
            return

        order = client.order_market_buy(
            symbol=token_name,
            quoteOrderQty=amount  # Покупаем токен на сумму в USDT
        )

    elif side == 'SELL':
        token_balance = get_balance(token_name.replace("USDT", ""))
        if token_balance < amount:
            print("❌ not enough token balance")
            return

        order = client.order_market_sell(
            symbol=token_name,
            quantity=amount
        )

    print("✅ created order:", order)


if __name__ == "__main__":
    print("📢 usdt balance check")
    usdt_balance = get_balance("USDT")
    print(f"💰 USDT: {usdt_balance}")

    if usdt_balance > 10:
        print("🛒 test transaction")
        open_order("BTCUSDT", "BUY", 10)  # Покупка BTC на 10 USDT
    else:
        print("⚠️ not enough usdt balance")
