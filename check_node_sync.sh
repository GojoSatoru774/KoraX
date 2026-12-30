#!/usr/bin/env bash
CLI="${1:-$HOME/bitcoin/build/bin/bitcoin-cli}"
DATADIR="${2:-$HOME/.korax}"
GENESIS_ATTENDU="00009694264733aaa603999e1013c735a166e05bfb43b356ac498c6b7efab0ab"

echo "=================================================================="
echo " VÉRIFICATION DU NŒUD EXTERNE KORAX (KORX)"
echo "=================================================================="

if ! "$CLI" -chain=korax -datadir="$DATADIR" getblockchaininfo >/dev/null 2>&1; then
  echo "[ERREUR] Impossible de joindre le nœud KoraX dans $DATADIR."
  echo "Vérifiez que bitcoind est bien démarré."
  exit 1
fi

GENESIS_LOCAL=$("$CLI" -chain=korax -datadir="$DATADIR" getblockhash 0)
BLOCKS=$("$CLI" -chain=korax -datadir="$DATADIR" getblockcount)
BEST_HASH=$("$CLI" -chain=korax -datadir="$DATADIR" getbestblockhash)
PEERS=$("$CLI" -chain=korax -datadir="$DATADIR" getconnectioncount)

echo "Dossier de données : $DATADIR"
echo "Bloc Genesis local : $GENESIS_LOCAL"
if [ "$GENESIS_LOCAL" = "$GENESIS_ATTENDU" ]; then
  echo "Statut Genesis     : VALIDE (correspond à la chaîne officielle KoraX)"
else
  echo "Statut Genesis     : ALERTE (Genesis différent de la chaîne officielle !)"
fi
echo "Hauteur de blocs   : $BLOCKS"
echo "Dernier hash       : $BEST_HASH"
echo "Pairs connectés    : $PEERS"
echo "------------------------------------------------------------------"
if [ "$PEERS" -eq 0 ]; then
  echo "[ATTENTION] Aucun pair connecté. Ajoutez un pair actif avec :"
  echo "  $CLI -chain=korax -datadir=\"$DATADIR\" addnode \"<IP_DU_PAIR>:28333\" \"onetry\""
fi
