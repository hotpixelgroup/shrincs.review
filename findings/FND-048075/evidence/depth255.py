# Builds a BIP32 extended public key (testnet version bytes) with depth byte 255.
# Key = compressed secp256k1 generator G (a valid curve point; not anyone's key).
# Run: python3 -I depth255.py   (standard library only)
import hashlib
A='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58c(b):
    b=b+hashlib.sha256(hashlib.sha256(b).digest()).digest()[:4]
    n=int.from_bytes(b,'big'); s=''
    while n: n,r=divmod(n,58); s=A[r]+s
    return '1'*(len(b)-len(b.lstrip(b'\0')))+s
def b58d(s):
    n=0
    for c in s: n=n*58+A.index(c)
    raw=n.to_bytes((n.bit_length()+7)//8,'big'); raw=b'\0'*(len(s)-len(s.lstrip('1')))+raw
    p,c=raw[:-4],raw[-4:]; assert hashlib.sha256(hashlib.sha256(p).digest()).digest()[:4]==c; return p
# secp256k1 generator G, compressed (a valid curve point; nobody's real key)
P=2**256-2**32-977
gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
assert (gy*gy-gx**3-7)%P==0
key=bytes([2+(gy&1)])+gx.to_bytes(32,'big')
payload=bytes.fromhex('043587cf')+bytes([255])+b'\x00\x00\x00\x01'+(0).to_bytes(4,'big')+bytes(32)+key
s=b58c(payload); d=b58d(s)
print('len',len(payload),'version',payload[:4].hex(),'depth',payload[4],'pubkey_prefix',hex(payload[45]))
print('tpub',s); print('roundtrip',d==payload,'checks: depth+1 =',payload[4]+1,'> 255:',payload[4]+1>255)
print('descriptor body: mr(pk_mr(%s/0))'%s)
