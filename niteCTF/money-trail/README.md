# MONEY TRAIL

Description: II randomly received a bunch of money on the Flow evm testnet: 0x58830b21870ebc891d15e469e01f6de78334f1af8c0905fafc63fbd34e726b18, I sent it as far as possible to emit some sus messages. hehe. Hopefully no one finds them.

Note: Ignore any transactions made after the CTF started

## Solution

Starting from the description, it can be understood that the flag could be contained in a message inside a "far as possible" transaction.

The adopted strategy was to extract all outgoing transactions starting from the recipient address of transaction 0x58830b21870ebc891d15e469e01f6de78334f1af8c0905fafc63fbd34e726b18, avoiding collecting duplicates, and to check each extracted transaction for the flag format within them.

```python
  # Search flag format
  if 'nite' in bytes.fromhex(txs[i]['input'][2:]).decode('utf-8'):
      print(bytes.fromhex(txs[i]['input'][2:]).decode('utf-8'))
```

The obtained flag is:

```text
nite{6o0d_J0b_n0w_Tr4c3_mY_m0n3r0}
```
