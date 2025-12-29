# BYTE DOUBLE CROSS

Description: I keep forgetting my flag, so I made a contract to check if I still remember it. Here it is: https://sepolia.etherscan.io/address/0x1d7E03675b15a6602A14Ff6321A2cc2ea16CF53C 

Given the bytecode, is it possible to decompile it to understand the general logic of the contract.

``` solidity
# Palkeoramix decompiler. 

def storage:
  unknownc91d4ca6 is array of uint256 at storage 0
  owner is addr at storage 1

def owner() payable: 
  return owner

def unknownc91d4ca6(uint256 _param1) payable: 
  require calldata.size - 4 >= 32
  require _param1 == _param1
  require _param1 < unknownc91d4ca6.length
  return unknownc91d4ca6[_param1]

#
#  Regular functions
#
def _fallback() payable: # default function
  revert

def unknownb8da5144() payable: 
  require calldata.size - 4 >= 32
  require cd <= 18446744073709551615
  require cd < calldata.size
  if ('cd', 4).length > 18446744073709551615:
      revert with 'NH{q', 65
  if (32 * ('cd', 4).length) + 128 > 18446744073709551615 or (32 * ('cd', 4).length) + 128 < 96:
      revert with 'NH{q', 65
  mem[64] = (32 * ('cd', 4).length) + 128
  mem[96] = ('cd', 4).length
  require cd * ('cd', 4).length) + 36 <= calldata.size
  idx = 0
  s = cd[4] + 36
  t = 128
  while idx < ('cd', 4).length:
      require cd[s] == cd[s]
      mem[t] = cd[s]
      idx = idx + 1
      s = s + 32
      t = t + 32
      continue 
  if ('cd', 4).length != unknownc91d4ca6.length:
      revert with 0, 'Wrong number of chunks'
  idx = 0
  while idx < ('cd', 4).length:
      if idx >= mem[96]:
          revert with 'NH{q', 50
      mem[mem[64] + 32] = mem[(32 * idx) + 128]
      mem[mem[64] + 64] = owner
      _38 = mem[64]
      mem[mem[64]] = 52
      mem[64] = mem[64] + 84
      _40 = sha3(mem[_38 + 32 len mem[_38]])
      if idx >= unknownc91d4ca6.length:
          revert with 'NH{q', 50
      mem[0] = 0
      if _40 != unknownc91d4ca6[idx]:
          revert with 0, 'Invalid Chunk'
      if idx == -1:
          revert with 'NH{q', 17
      idx = idx + 1
      continue 
  return 1
```

Once the memory chunks containing the hashes were recovered, it was enough to apply a partial brute force of the flag on which to compute the keccak and compare it with the hashes inside the chunks.

The obtained flag is:

```text
nite{Pr1v8_v4r$_4r3_n07_pRiv473}
```
