from web3 import Web3
from eth_account import Account

# ---------- Налаштування ----------
PRIVATE_KEY = "0xYourPrivateKeyHere"  # Твій приватний ключ
WALLET_ADDRESS = "0xYourWalletAddressHere"  # Твій гаманець
RPC = "https://bsc-dataseed1.binance.org/"  # Основний BNB RPC
PANCAKE_ROUTER = "0x10ED43C718714eb63d5aA57B78B54704E256024E"  # PancakeSwap V2 Router
USDT_ADDRESS = Web3.to_checksum_address("0x55d398326f99059fF775485246999027B3197955")  # USDT
BTCB_ADDRESS = Web3.to_checksum_address("0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c")  # BTCB

web3 = Web3(Web3.HTTPProvider(RPC))
account = Account.from_key(PRIVATE_KEY)

# ABI PancakeSwap Router
PANCAKE_ABI = '[{"constant":false,"inputs":[{"name":"amountIn","type":"uint256"},{"name":"amountOutMin","type":"uint256"},{"name":"path","type":"address[]"},{"name":"to","type":"address"},{"name":"deadline","type":"uint256"}],"name":"swapExactTokensForTokens","outputs":[{"name":"amounts","type":"uint256[]"}],"payable":false,"stateMutability":"nonpayable","type":"function"}]'

router = web3.eth.contract(address=PANCAKE_ROUTER, abi=PANCAKE_ABI)

def buy_bitcoin(amount_usdt):
    amount = web3.to_wei(amount_usdt, "ether")  # сума в USDT (18 decimals)
    deadline = web3.eth.get_block("latest")["timestamp"] + 60  # 60 секунд

    path = [USDT_ADDRESS, BTCB_ADDRESS]  # шлях обміну USDT -> BTCB

    txn = router.functions.swapExactTokensForTokens(
        amount, 0, path, WALLET_ADDRESS, deadline
    ).build_transaction({
        "from": WALLET_ADDRESS,
        "gas": 250000,
        "gasPrice": web3.to_wei(5, "gwei"),
        "nonce": web3.eth.get_transaction_count(WALLET_ADDRESS)
    })

    # Підписуємо транзакцію
    signed_txn = web3.eth.account.sign_transaction(txn, PRIVATE_KEY)
    tx_hash = web3.eth.send_raw_transaction(signed_txn.rawTransaction)
    print(f"Транзакція відправлена: {web3.to_hex(tx_hash)}")

buy_bitcoin(10)  # Купити Bitcoin на 10 USDT
