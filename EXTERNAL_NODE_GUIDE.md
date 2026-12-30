# Guide d'installation d'un nœud externe KoraX (KORX)

Ce guide permet à tout opérateur disposant d'un ordinateur (Linux/macOS) ou d'un téléphone Android (Termux) de compiler, configurer et connecter un nœud **KoraX (KORX)** au réseau P2P.

> **Note sur l'état du réseau :** KoraX est un réseau Proof-of-Work indépendant (offre maximale : 21 000 000 KORX, allocation créateur : 0 KORX). Le réseau est actuellement en phase de déploiement P2P sur connexion directe : aucun serveur DNS seed public n'est encore actif, la connexion initiale s'effectue en renseignant l'adresse d'un pair actif (`addnode`).

---

## 1. Paramètres réseau officiels
- **Identifiant de chaîne (`chain`) :** `korax`
- **Port P2P actif :** `28333`
- **Port RPC local (non public) :** `28332`
- **Hash du Bloc Genesis :** `00009694264733aaa603999e1013c735a166e05bfb43b356ac498c6b7efab0ab`
- **Format d'adresse :** Bech32 (`korax1...`)

---

## 2. Installation et compilation depuis les sources

### Sur Linux (Ubuntu / Debian)
```bash
sudo apt update && sudo apt install -y build-essential cmake pkg-config libevent-dev libboost-dev libsqlite3-dev git
git clone -b korax https://github.com/GojoSatoru774/KoraX.git ~/korax-src
cd ~/korax-src
cmake -B build -DBUILD_GUI=OFF -DBUILD_TESTS=OFF
cmake --build build -j\$(nproc)
```

### Sur Android (Termux)
```bash
pkg update && pkg install -y clang cmake ninja pkg-config libevent boost sqlite git
git clone -b korax https://github.com/GojoSatoru774/KoraX.git ~/korax-src
cd ~/korax-src
cmake -B build -G Ninja -DBUILD_GUI=OFF -DBUILD_TESTS=OFF
cmake --build build -j2
```

---

## 3. Configuration du nœud et sécurité RPC

1. Créez le répertoire de données :
   ```bash
   mkdir -p ~/.korax
   ```
2. Copiez le modèle de configuration adapté (`korax.conf.example` sur ordinateur, ou `korax-mobile.conf.example` sur Android) vers `~/.korax/bitcoin.conf`.
3. Ajoutez au moins un pair actif fourni par un opérateur du réseau :
   ```ini
   addnode=<ADRESSE_IP_OU_DOMAINE_DU_PAIR>:28333
   ```

> **Règle de sécurité critique :** Ne modifiez jamais `rpcbind=127.0.0.1` ni `rpcallowip=127.0.0.1`. Exposer l'interface RPC sur Internet permettrait à des tiers de prendre le contrôle de votre nœud ou de vider son portefeuille. Ouvrez uniquement le port P2P **`28333`** si vous souhaitez accepter des connexions entrantes.

---

## 4. Démarrage et vérification de synchronisation

### Démarrer le démon KoraX
```bash
~/korax-src/build/bin/bitcoind -chain=korax -datadir="$HOME/.korax" -conf="HOME/.korax/bitcoin.conf" -daemon
```

### Forcer une connexion manuelle à chaud (sans redémarrer)
```bash
~/korax-src/build/bin/bitcoin-cli -chain=korax -datadir="$HOME/.korax" addnode "<ADRESSE_IP_DU_PAIR>:28333" "onetry"
```

### Vérifier le Bloc Genesis, les pairs et la hauteur de chaîne
Exécutez le script fourni :
```bash
./check_node_sync.sh ~/korax-src/build/bin/bitcoin-cli ~/.korax
```
Ou manuellement via `bitcoin-cli` :
```bash
~/korax-src/build/bin/bitcoin-cli -chain=korax -datadir="$HOME/.korax" getblockhash 0
~/korax-src/build/bin/bitcoin-cli -chain=korax -datadir="$HOME/.korax" getblockchaininfo
~/korax-src/build/bin/bitcoin-cli -chain=korax -datadir="$HOME/.korax" getpeerinfo
```

### Arrêter proprement le nœud
```bash
~/korax-src/build/bin/bitcoin-cli -chain=korax -datadir="$HOME/.korax" stop
```
