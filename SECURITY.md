# État de Sécurité, Risques & Transparence — KoraX (KORX)

## 1. Règles vérifiées par tests unitaires (`korax_block_tests`)
- Plafond global strict à `21 000 000 KORX`.
- Allocation créateur exacte de `0 KORX (0 % allocation créateur)` au bloc 1.
- Récompense minière de `50 KORX` au bloc 2, halving à `210 000` blocs et plafond minier à `21 000 000 KORX`.

## 2. Limites actuelles connues
- **Absence d'audit externe** : Le code n'a pas encore subi d'audit indépendant.
- **Faible hashrate initial** : La difficulté de départ (`0x1f00ffff`) est basse. Tant que peu de mineurs indépendants sécurisent le réseau, la chaîne reste vulnérable à une réorganisation.
- **Infrastructure mobile** : Le déploiement de nœuds permanents sur serveurs Linux dédiés est nécessaire pour renforcer la disponibilité.
