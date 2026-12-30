# Guide de Connexion Nœud & Minage — KoraX (KORX)

## 1. Prérequis techniques
- Système : Linux (Ubuntu 22.04+), macOS ou Android (Termux)
- RAM : 2 Go minimum | Stockage : 10 Go minimum
- Dépendances : `cmake`, `g++`, `libboost-dev`, `libevent-dev`, `libsqlite3-dev`

## 2. Compilation depuis GitHub
```bash
git clone https://github.com
cd korax
cmake -B build && cmake --build build -j\$(nproc)
```

## 3. Configuration (`korax.conf`)
```ini
chain=korax
server=1
listen=1
port=28333
rpcport=28332
fallbackfee=0.0001
```

## 4. Démarrage & Minage
```bash
./build/bin/bitcoind -chain=korax -daemon
./build/bin/bitcoin-cli -chain=korax createwallet "miner"
ADDR=\$(./build/bin/bitcoin-cli -chain=korax -rpcwallet=miner getnewaddress "" "bech32")
./build/bin/bitcoin-cli -chain=korax generatetoaddress 1 "\$ADDR"
```
