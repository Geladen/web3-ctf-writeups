from web3 import Web3
import string
import itertools

w3 = Web3(Web3.HTTPProvider('https://eth-sepolia-testnet.api.pocket.network'))

contract_address = '0x1d7E03675b15a6602A14Ff6321A2cc2ea16CF53C'

bytecode = w3.eth.get_code(contract_address).hex()

owner_bytes = w3.eth.get_storage_at(contract_address,1).lstrip(b'\x00')

# base slot with kekkak
slot = 0
encoded = slot.to_bytes(32, 'big')  # uint256(0) in 32 byte
base_slot = Web3.keccak(encoded)  

base_slot_int = int.from_bytes(base_slot, 'big')

slots=[]

for i in range(8):
    slot = w3.eth.get_storage_at(contract_address,base_slot_int+i)
    slots.append(slot.hex())
    print(slot.hex())

alphabet = string.ascii_letters + string.digits + '{}_!@#$%&*();:.,?'
MAX = 4 

combs = [''.join(p) for p in itertools.product(alphabet, repeat=MAX)]

flag = ''

for i in range(len(slots)):
    for c in combs:

        c_bytes = c.encode('utf-8')
        c_bytes32 = c_bytes.ljust(32, b'\0')
        hash = Web3.keccak(c_bytes32+owner_bytes).hex()

        if hash == slots[i]:
            flag+=c
            print(c)
            break

print(flag)
    