# Dossier Technique & Candidature de Cotation — KoraX (KORX)

## 1. Spécifications de la Blockchain
- **Nom / Symbole** : KoraX (KORX)
- **Consensus** : Proof-of-Work SHA-256d (architecture Bitcoin Core)
- **Offre maximale** : 21 000 000 KORX (`MAX_MONEY` verrouillé dans `src/consensus/amount.h`)
- **Distribution initiale** : 0 KORX (0 % allocation créateur) (Bloc 1 — Allocation créateur)
- **Récompense minière** : 21 000 000 KORX au total (50 KORX/bloc dès le bloc 2, halving tous les 210 000 blocs)
- **Temps de bloc cible** : 10 minutes | **Ajustement difficulté** : 2016 blocs
- **Format d'adresse** : Bech32 (`korax1...`) | **Port P2P** : `28333`
- **Hash Genesis** : `00009694264733aaa603999e1013c735a166e05bfb43b356ac498c6b7efab0ab`
- **API Publique en direct** : https://trycloudflare.com
- **GitHub** : https://github.com
- **Site & Explorateur** : https://vercel.app

## 2. Feuille de route vers un marché réel & graphique de prix
- **Étape A (Décentralisation)** : Ouverture du code source et déploiement de nœuds communautaires indépendants.
- **Étape B (Échanges & Liquidité)** : Premiers échanges P2P vérifiés entre mineurs et utilisateurs, puis création d'un pont Wrapped KORX (`wKORX`) sur réseau EVM (Polygon/BNB) pour ouvrir un pool de liquidité DEX.
- **Étape C (Graphiques DexScreener & TradingView)** : Une fois le pool DEX actif avec des échanges réels, le graphique apparaît automatiquement sur DexScreener, puis sur TradingView après référencement sur une plateforme partenaire.
