# Dossier Officiel de Cotation & Lancement — KoraX (KORX)

## 1. Communiqué Officiel de Lancement
**KoraX (KORX)** lance son réseau blockchain Proof-of-Work indépendant basé sur l'architecture Bitcoin Core avec un bloc Genesis dédié, un algorithme **SHA-256d**, une offre maximale plafonnée à **21 000 000 KORX** et une **allocation créateur de 0 KORX (0 % de pré-minage)**. Chaque bloc validé émet une récompense initiale de **50 KORX** avec un halving programmé tous les **210 000 blocs** (temps cible : 10 minutes).

## 2. Fiche Technique Vérifiée
- **Nom / Symbole :** KoraX (`KORX`)
- **Consensus :** Proof-of-Work (`SHA-256d`)
- **Offre Maximale (`MAX_MONEY`) :** `21 000 000 KORX`
- **Pré-minage / Allocation fondateur :** `0 KORX` (Bloc 1 à 0 KORX, émission à partir du Bloc 2)
- **Récompense initiale :** `50 KORX` / bloc | **Halving :** `210 000` blocs
- **Port P2P officiel :** `28333` | **Magic Bytes :** `0x4B4F5258` (`KORX`)
- **Format d'adresses :** Bech32 (`korax1...`)
- **Hash du Bloc Genesis :** `00009694264733aaa603999e1013c735a166e05bfb43b356ac498c6b7efab0ab`
- **Code source & Documentation :** https://github.com
- **Portail officiel :** https://vercel.app

## 3. Plateformes Ciblées & Exigences de Candidature (Sans promesse de cotation)
*Statut actuel : Aucune cotation n'est encore acquise. Les dossiers ci-dessous préparent les candidatures officielles dès que plusieurs opérateurs externes auront rejoint le réseau P2P :*

1. **Agrégateurs de données (CoinGecko / CoinMarketCap) :**
   - *Exigences :* Dépôt GitHub public actif, explorateur fonctionnel avec API d'offre en circulation (`/api/circulating-supply`), au moins un marché actif avec liquidité vérifiable.
2. **Plateformes adaptées aux blockchains PoW indépendantes (Xeggex, NonKYC, TradeOgre, FreiExchange) :**
   - *Exigences :* Démon Linux compilable (`bitcoind` + `bitcoin-cli`) compatible RPC standard Bitcoin Core, documentation claire du port P2P (`28333`), stabilité de la chaîne et absence de pré-minage caché.

## 4. FAQ Publique
- **KoraX est-il un token ERC-20 ou une blockchain native ?** KoraX est une blockchain native indépendante Proof-of-Work dérivée de Bitcoin Core.
- **Y a-t-il eu un pré-minage ?** Non, l'allocation du créateur au Bloc 1 est strictement de `0 KORX`.
- **Quel port ouvrir pour participer au réseau ?** Le port P2P `28333`. Ne jamais ouvrir le port RPC (`28332`).
