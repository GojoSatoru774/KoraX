import struct
import hashlib

def serialize_script(script_bytes):
    if len(script_bytes) < 76:
        return bytes([len(script_bytes)]) + script_bytes
    elif len(script_bytes) <= 255:
        return b'\x4c' + bytes([len(script_bytes)]) + script_bytes
    return b'\x4d' + struct.pack('<H', len(script_bytes)) + script_bytes

def calculate_genesis():
    # 1. Alignement strict avec CreateGenesisBlock de Bitcoin Core / KoraX
    pszTimestamp = b"KoraX genesis block - independent network"
    
    # Clé publique standard utilisée pour verrouiller la transaction de départ
    pubkey = bytes.fromhex("04678afdb0fe5548271967f1a67130b7105cd6a828e03909a67962e0ea1f61deb649f6bc3f4cef38c4f35504e51ec112de5c384df7ba0b8d578a4c702b6bf11d5f")

    nTime = 1792021200 # 15 Octobre 2026
    nBits = 0x207fffff # Difficulté minimale
    nVersion = 1
    genesisReward = 5000000 * 100000000 # Allocation Créateur : 5 000 000 KORX

    # 2. Construction de la transaction Coinbase (txNew) conforme au C++
    # En C++, le scriptSig commence par le nBits compact poussé sur la pile, puis le nTime (ici absent), puis le pszTimestamp
    prefix = b'\x04' + struct.pack('<I', 486604799) + b'\x01\x04'
    scriptSig = prefix + serialize_script(pszTimestamp)
    scriptPubKey = serialize_script(pubkey) + b'\xac' # OP_CHECKSIG

    tx = struct.pack('<I', 1) # version
    tx += b'\x01' # vin count
    tx += b'\x00' * 32 + struct.pack('<I', 0xffffffff) # prevout outpoint (null)
    tx += serialize_script(scriptSig)
    tx += struct.pack('<I', 0xffffffff) # sequence
    tx += b'\x01' # vout count
    tx += struct.pack('<Q', genesisReward)
    tx += serialize_script(scriptPubKey)
    tx += struct.pack('<I', 0) # locktime

    # Calcul de la racine de Merkle (Double SHA256 de la TX)
    hashMerkleRoot = hashlib.sha256(hashlib.sha256(tx).digest()).digest()

    print(f"Merkle Root à copier : {hashMerkleRoot[::-1].hex()}")

    # 3. Préparation du Header du Bloc pour le minage express
    header_base = struct.pack('<I', nVersion) + b'\x00'*32 + hashMerkleRoot + struct.pack('<I', nTime) + struct.pack('<I', nBits)

    # Difficulté extrêmement facile correspondant à 0x207fffff
    target = 0x7fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff

    nonce = 0
    while nonce < 0xffffffff:
        header = header_base + struct.pack('<I', nonce)
        block_hash = hashlib.sha256(hashlib.sha256(header).digest()).digest()
        hash_int = int.from_bytes(block_hash, 'little')

        if hash_int < target:
            print(f"\n🎉 BLOC GENESIS REUSSIT !")
            print(f"nNonce       : {nonce}")
            print(f"nTime        : {nTime}")
            print(f"nBits        : {hex(nBits)}")
            print(f"Hash Genesis : {block_hash[::-1].hex()}")
            return
        nonce += 1

if __name__ == "__main__":
    calculate_genesis()
