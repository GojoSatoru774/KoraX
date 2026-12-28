# Guide des Portefeuilles & Sécurité des Clés — KoraX (KORX)

## 1. Création et chiffrement
```bash
./build/bin/bitcoin-cli -chain=korax createwallet "mon_wallet"
./build/bin/bitcoin-cli -chain=korax -rpcwallet=mon_wallet encryptwallet "MOT_DE_PASSE_FORT"
```

## 2. Sauvegarde et restauration
- **Sauvegarder** : `./build/bin/bitcoin-cli -chain=korax -rpcwallet=mon_wallet backupwallet "/chemin/backup_korax.dat"`
- **Restaurer** : `./build/bin/bitcoin-cli -chain=korax restorewallet "wallet_restaure" "/chemin/backup_korax.dat"`
- **Sécurité** : Ne partagez jamais votre fichier `wallet.dat` ni vos clés privées (`dumpprivkey`).
