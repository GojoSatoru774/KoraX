# Livre Blanc Technique — KoraX (KORX)

## 1. Architecture & Indépendance
KoraX est un réseau pair-à-pair décentralisé bâti sur l'architecture de Bitcoin Core, isolé grâce à un bloc Genesis propre, des identifiants réseau uniques (`KORX`) et un format d'adresse natif SegWit Bech32 (`korax1...`).

## 2. Politique Monétaire Déterministe
L'émission totale de KORX est strictement bornée à **20 000 000 KORX** dans la couche de consensus (`src/consensus/amount.h` et `src/validation.cpp`) :
- **Hauteur 0 (Genesis)** : `0 KORX` dépensable.
- **Hauteur 1** : `5 000 000 KORX` attribués au script fondateur vérifié par consensus.
- **Hauteur 2 à 209 999** : `50 KORX` par bloc.
- **Halving** : Division par 2 tous les `210 000 blocs` jusqu'à épuisement exact des `15 000 000 KORX` destinés aux mineurs.
