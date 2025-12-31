import requests

API_URL = "https://evm-testnet.flowscan.io/api"

def get_transactions(address):
    params = {
        "module": "account",
        "action": "txlist",
        "address": address,
    }

    reply = requests.get(API_URL, params=params, timeout=10).json()
    
    if reply.get("status") == "1" and reply.get("result"):
        return reply["result"]
    
    return []     

current_address = "0xfb1e691adac8361ba054626733bc4b701568da8a"
visited_transactions = set()
txs = []
i = 0
while True:
    
    # Add new transactions to the list
    transactions = get_transactions(current_address)
    for t in transactions:
        if t['from'] == current_address:
            if t['hash'] not in visited_transactions:
                txs.append(t)
                visited_transactions.add(t['hash'])

    try:
        current_address=txs[i]['to']
    except:
        print("Not found in", i, "transactions")
        exit()

    # Search flag format
    if 'nite' in bytes.fromhex(txs[i]['input'][2:]).decode('utf-8'):
        print(bytes.fromhex(txs[i]['input'][2:]).decode('utf-8'))
        exit()

    i+=1