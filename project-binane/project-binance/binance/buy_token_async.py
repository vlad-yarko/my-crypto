from binance import AsyncClient
from aiohttp import ClientSession
from dotenv import load_dotenv, find_dotenv
from bs4 import BeautifulSoup

import os
import asyncio


asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

load_dotenv(find_dotenv())

api_key = os.getenv('BINANCE_API_KEY')
api_secret = os.getenv('BINANCE_SEC_KEY')

client = AsyncClient(api_key, api_secret)

token_name = 'YZYUSDT'
binance_listing_url = 'https://www.binance.com/en/support/announcement/list/48'


async def is_listed():
    async with ClientSession() as session:
        async with session.get(binance_listing_url) as response:
            html = await response.text()
            soup = BeautifulSoup(html, 'lxml')
            tokens = soup.find_all(class_='typography-body1-1')
            main_token = None
            for token in tokens:
                if 'yzy' in token.text.lower():
                    main_token = True
                    break
            return main_token


async def get_balance(asset):
    balance = await client.get_asset_balance(asset=asset)
    return float(balance['free']) if balance else 0.0


async def open_order(token_name, side, amount):
    if side == 'BUY':
        usdt_balance = await get_balance('USDT')
        if usdt_balance < amount:
            print("not enough balance")
            return

        order = await client.order_market_buy(
            symbol=token_name,
            quoteOrderQty=amount
        )

    elif side == 'SELL':
        token_balance = await get_balance(token_name.replace("USDT", ""))
        if token_balance < amount:
            print("not enough tokens")
            return

        order = await client.order_market_sell(
            symbol=token_name,
            quantity=amount
        )

    print("created order:", order)


async def main():
    print("📢 usdt balance check")
    usdt_balance = await get_balance("USDT")
    print(f"💰 USDT: {usdt_balance}")

    if usdt_balance > 10:
        if await is_listed():
            await open_order(token_name, "BUY", 10)  # Покупка BTC на 10 USDT
            print('Success')
        else:
            print('Token is not listed')
    else:
        print("⚠️ not enough usdt balance")


while True:
    loop = asyncio.get_event_loop()
    loop.run_until_complete(main())
