# Bot Bitcoin (argent fictif)

Ce programme **ne passe aucun ordre réel** et n'est relié à aucun compte.

## Lancer
1. Installer Python 3.9 ou plus (python.org).
2. Dans ce dossier : `python3 bot.py` (Windows : `py bot.py`).
3. Ouvrir http://localhost:8765

`python3 bot.py --strategie ict` lance la version ICT/SMC. Une stratégie à la fois.
L'ordinateur doit rester allumé et connecté. Après une coupure, le bot reprend où il en était.

## Ce qu'il fait
- **Tendance** : analyse à chaque bougie de 4 h, prix et protection vérifiés toutes les 20 s. Environ 10 opérations par an.
- **ICT / SMC** : analyse à chaque bougie de 1 h. Règles écrites en tête de `smc.py`.
- Risque visé : 1 % du compte par opération, sans levier. Arrêt définitif à -25 %.

## Résultats sur données jamais utilisées pour le réglage (2022 - nov. 2026, commission 0,40 %)
| | 1 000 € deviennent | Pire chute |
|---|---|---|
| Tendance | 1 259 € | 15,7 % |
| Acheter et garder | 1 284 € | 67,2 % |
| ICT / SMC (variante choisie) | 786 € | 24 % |
| ICT / SMC « du manuel » | 412 € | 61 % |

Limites : sans ses 3 meilleures opérations, la version Tendance finit à 811 €. Elle a été préférée à une version
multi-cryptos (`essai-v2-rejete/`) après lecture de ces mêmes résultats, donc ils sont un peu flatteurs.
Test fait sur BTC/USDT (Binance) ; le direct lit BTC/EUR (Kraken). Les résultats passés ne garantissent rien.

## Vérifier soi-même
`python3 test_bot.py` (contrôles), `python3 backtest.py` et `python3 backtest_smc.py` (demandent `pip install numpy`).
