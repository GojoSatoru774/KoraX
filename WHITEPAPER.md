# KoraX (KORX)
## Livre blanc technique — Version consolidée

**Date de publication initiale :** 11 octobre 2026
**Date cible du lancement du réseau principal :** 1er janvier 2027
**Statut :** Projet en développement

---

## Résumé

KoraX est un projet de blockchain indépendante open source fondé sur une architecture dérivée de Bitcoin Core.

Son objectif est de développer un réseau pair-à-pair permettant aux participants de transférer et de vérifier des actifs numériques selon des règles communes, transparentes et vérifiables.

KoraX repose sur la transparence du code source, la vérification indépendante et un mécanisme de consensus Proof-of-Work.

Ce document décrit les objectifs et les paramètres techniques du protocole. La publication de ce document ne constitue pas une preuve que toutes les fonctionnalités du réseau sont opérationnelles.

## 1. Architecture et indépendance

KoraX utilise une architecture dérivée de Bitcoin Core avec ses propres paramètres réseau.

Les éléments spécifiques comprennent :

- Un bloc Genesis propre.
- Des identifiants réseau uniques KORX.
- Des adresses natives SegWit Bech32 de format korax1...
- Un mécanisme de consensus SHA-256d Proof-of-Work.
- Des règles monétaires propres au protocole.
- Des nœuds participant à la validation et à la propagation des transactions.

L'objectif est de construire un réseau indépendant pouvant fonctionner sans dépendre d'une autorité centrale pour valider chaque transaction.

## 2. Politique monétaire

L'offre maximale de KoraX est fixée à :

**21 000 000 KORX.**

L'ensemble de l'émission est destiné aux récompenses de minage selon les règles du consensus.

Paramètres fondamentaux :

- Offre maximale : 21 000 000 KORX.
- Allocation réservée au créateur : 0 KORX.
- Préallocation spéciale : aucune.
- Récompense initiale : 50 KORX par bloc éligible.
- Intervalle cible entre les blocs : 10 minutes.
- Halving : tous les 210 000 blocs.
- Méthode d'émission : récompenses de minage.

### 2.1 Genesis et premières récompenses

Le bloc Genesis ne crée aucune récompense dépensable.

Le bloc 1 ne comporte aucune allocation spéciale au créateur.

Selon la configuration technique documentée, les récompenses ordinaires commencent au bloc 2. Elles sont soumises aux règles de validation du consensus.

### 2.2 Réduction des récompenses

La récompense est divisée par deux tous les 210 000 blocs.

Cette réduction progressive vise à contrôler l'émission monétaire sur le long terme.

Le plafond de 21 millions de KORX doit être imposé par les règles de consensus et vérifié indépendamment.

## 3. Vision et objectifs

Les objectifs du projet sont :

- Permettre les transferts de KORX entre utilisateurs.
- Développer un logiciel open source.
- Publier des règles de fonctionnement transparentes.
- Permettre la vérification indépendante des transactions.
- Favoriser la participation des opérateurs de nœuds et des développeurs.
- Construire progressivement un réseau distribué et résilient.

La décentralisation effective dépendra de la diversité des participants et de leur capacité à faire fonctionner indépendamment le réseau.

## 4. Fonctionnement du réseau

### 4.1 Transactions

Les transactions sont signées cryptographiquement afin de permettre le transfert des actifs entre adresses.

### 4.2 Vérification

Les nœuds vérifient les transactions selon les règles du protocole. Les transactions non conformes doivent être rejetées.

### 4.3 Registre distribué

La blockchain conserve l'historique des blocs et des transactions validés par le réseau.

### 4.4 Consensus

KoraX utilise le mécanisme SHA-256d Proof-of-Work.

Les participants contribuent à la production et à la vérification des blocs selon les règles de difficulté et de validation du protocole.

### 4.5 Minage

Les mineurs produisent des blocs et peuvent recevoir les récompenses prévues par le consensus.

Aucune adresse ne bénéficie d'une allocation privilégiée réservée au créateur.

### 4.6 Sécurité

La sécurité repose notamment sur :

- La cryptographie.
- La validation des transactions.
- La vérification des blocs.
- Les tests du logiciel.
- L'examen public du code source.
- La protection contre la création monétaire excessive.

## 5. Décentralisation et open source

Le code source de KoraX doit être accessible publiquement afin de permettre son examen, son utilisation et les contributions de la communauté.

La publication du code ne garantit pas à elle seule la décentralisation. Celle-ci dépendra du nombre et de la diversité des opérateurs, de la distribution de la puissance de calcul et de la gouvernance du réseau.

## 6. Distribution et émission

La totalité de l'offre maximale est destinée à être émise selon les règles de minage.

Aucune allocation initiale n'est réservée au créateur.

Les règles monétaires doivent être appliquées par le logiciel et vérifiables dans l'historique de la blockchain.

Aucune distribution ne doit être annoncée comme réalisée sans preuve vérifiable sur le réseau.

## 7. Développement et calendrier

### 11 octobre 2026 — Publication initiale
Publication de la première version du livre blanc.

### Octobre à novembre 2026 — Développement
Développement de l'architecture, des règles monétaires et des composants du réseau.

### 1er décembre 2026 — Objectif de testnet
Objectif de mise en place d'un réseau de test.

### Décembre 2026 — Tests et corrections
Vérification du consensus, des transactions, des récompenses et des limites monétaires.

### 1er janvier 2027 — Date cible du mainnet
Date envisagée pour le lancement public du réseau principal, sous réserve de validation technique et de sécurité.

## 8. Transparence et vérification

Les paramètres du protocole, le code source et les règles monétaires doivent pouvoir être examinés indépendamment.

Les utilisateurs et contributeurs doivent pouvoir vérifier les informations annoncées à partir du logiciel et des données publiques du réseau.

## 9. Conclusion

KoraX vise à devenir un réseau blockchain indépendant, transparent et ouvert à la participation.

Sa politique monétaire repose sur une offre maximale de 21 millions de KORX, sans allocation réservée au créateur, avec une émission organisée par le minage.

La réalisation de cette vision dépendra de la qualité du logiciel, de la sécurité du protocole, de la vérification indépendante et de l'adoption volontaire par les participants.

**KoraX — KORX**
