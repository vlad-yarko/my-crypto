from binance.client import Client
import os
from time import sleep


api_key = os.getenv('BINANCE_API_KEY')
api_secret = os.getenv('BINANCE_SEC_KEY')

client = Client(api_key, api_secret, testnet=True)

token_name = '"PAIR" (BTCUSDT, ETHUSDT)'


def get_balance(asset):
    balance = client.get_asset_balance(asset=asset)
    return float(balance['free']) if balance else 0.0


def open_order(token_name, side, amount):
    if side == 'BUY':
        usdt_balance = get_balance('USDT')
        if usdt_balance < amount:
            print("not enough balance")
            return

        order = client.order_market_buy(
            symbol=token_name,
            quoteOrderQty=amount
        )

    elif side == 'SELL':
        token_balance = get_balance(token_name.replace("USDT", ""))
        if token_balance < amount:
            print("not enough tokens")
            return

        order = client.order_market_sell(
            symbol=token_name,
            quantity=amount
        )

    print("created order:", order)


while True:
    open_order(
        token_name=token_name,
        side='BUY',
        amount=1
    )
    sleep(1)
