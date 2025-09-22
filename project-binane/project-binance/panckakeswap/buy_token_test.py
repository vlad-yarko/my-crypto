from web3 import Web3
from web3.exceptions import Web3RPCError
from dotenv import load_dotenv, find_dotenv

import os
import json
from time import time
import ast


load_dotenv(find_dotenv())

# web3 = Web3(Web3.HTTPProvider(os.getenv('RPC')))
web3 = Web3(Web3.HTTPProvider('https://data-seed-prebsc-1-s1.binance.org:8545/'))

# usdt = '0x55d398326f99059fF775485246999027B3197955'
# btcb = '0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c'


# WALLET_ADDRESS = web3.to_checksum_address(os.getenv('TEST_WALLET_ADDRESS'))
# PRIVATE_KEY = os.getenv('TEST_PRIVATE_KEY')
WALLET_ADDRESS = web3.to_checksum_address('0xcFaB24Be5f6881E35D9153F8A71F5F89589bca58')
PRIVATE_KEY = 'b9d920d976de29dd6976c2c2e91df4e8ba91f4007ca20002c9b97bdf9de2038e'
PAN_ROUTER_CONTRACT_ADRESS = os.getenv('PAN_ROUTER_CONTRACT_ADRESS')
BTCB_ADDRESS = '0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c'

with open('panabi.json') as file:
    panabi = json.load(file)


if web3.is_connected():
    print('Connect')
else:
    print('Problem')


wei_balance = web3.eth.get_balance(WALLET_ADDRESS)
ethereum_balance = web3.from_wei(wei_balance, 'ether')

print(wei_balance)
print(ethereum_balance)


contract = web3.eth.contract(address=PAN_ROUTER_CONTRACT_ADRESS, abi=panabi)


def buy_btcb():
    nonce = web3.eth.get_transaction_count(WALLET_ADDRESS)
    token_to_buy = web3.to_checksum_address(BTCB_ADDRESS)
    # wbnb = web3.to_checksum_address('0xbb4cdb9cbd36b01bd1cbaebf2de08d9173bc095c')
    weth = web3.to_checksum_address('0xC02aaA39b223FE8D0A0e5C4F27EdD6d2d2b5b3bA')
    # path = [wbnb, token_to_buy]
    path = [weth, token_to_buy]
    txn = contract.functions.swapExactETHForTokens(
        0,
        path,
        WALLET_ADDRESS,
        int(time()) + 300
    ).build_transaction({
        'value': web3.to_wei(0.1, 'ether'),
        'from': WALLET_ADDRESS,
        'gas': 200000,
        'gasPrice': web3.to_wei('5', 'gwei'),
        'nonce': nonce
    })
    try:
        signed_transaction = web3.eth.account.sign_transaction(txn, PRIVATE_KEY)
        tx_token = web3.eth.send_raw_transaction(signed_transaction.raw_transaction)
        print(f'token hash -', web3.to_hex(tx_token))
    except Web3RPCError as e:
        code = ast.literal_eval(e.args[0])['code']
        if code == -32000:
            print('Not enough balance')
        else:
            print(e)


while True:
    start = time()
    buy_btcb()
    print(time() - start)
