from web3 import Web3
import os
from dotenv import load_dotenv

load_dotenv()

RPC_URL = os.getenv("RPC")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")
MY_ADDRESS = os.getenv("MY_ADDRESS")

web3 = Web3(Web3.HTTPProvider(RPC_URL))

if web3.isConnected():
    print("[+] Connected to BSC")
else:
    print("[-] Failed to connect")


ROUTER = "0x10ED43C718714eb63d5aA57B78B54704E256024E"
TOKEN = "0xYourTokenAddressHere"  # Токен, який хочеш купити (наприклад CAKE або інший)

abi = open("pancake_router_abi.json").read()
contract = web3.eth.contract(address=Web3.toChecksumAddress(ROUTER), abi=abi)

def buy_token(amount):
    amount_in_wei = web3.toWei(amount, 'ether')
    token_address = Web3.toChecksumAddress(TOKEN)

    path = [Web3.toChecksumAddress(web3.toChecksumAddress("0xBB4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c")), token_address]
    deadline = web3.eth.get_block('latest')['timestamp'] + 60  # 1 хвилина

    txn = contract.functions.swapExactETHForTokens(
        0,
        path,
        MY_ADDRESS,
        deadline
    ).buildTransaction({
        'from': MY_ADDRESS,
        'value': amount_in_wei,
        'gas': 200000,
        'gasPrice': web3.toWei('5', 'gwei'),
        'nonce': web3.eth.getTransactionCount(MY_ADDRESS),
    })

    signed_txn = web3.eth.account.sign_transaction(txn, PRIVATE_KEY)
    tx_hash = web3.eth.send_raw_transaction(signed_txn.rawTransaction)
    print(f"Transaction hash: {web3.toHex(tx_hash)}")
