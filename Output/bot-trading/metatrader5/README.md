# Bot Tendance pour MetaTrader 5 (démo)

Refuse de démarrer sur un compte réel ou sur un autre marché que le Bitcoin.

## Installer (sur ordinateur, pas sur iPhone)
1. Installer MetaTrader 5, puis Fichier > Ouvrir un compte > compte **démo**. Capital fictif conseillé : 10 000.
2. Fichier > Ouvrir le dossier des données > `MQL5` > `Experts` : y copier `BotTendanceDemo.mq5`.
3. Double-cliquer sur le fichier : MetaEditor s'ouvre. Appuyer sur **F7** et vérifier « 0 errors ».
4. Dans MetaTrader, ouvrir un graphique BTCUSD, puis y glisser le robot depuis le Navigateur (Expert Advisors).
5. Cocher « Autoriser l'algo trading », valider, puis activer le bouton **Algo Trading** en haut.

Le texte « BOT TENDANCE, COMPTE DEMO » s'affiche sur le graphique. Première analyse à la bougie de 4 h suivante.

## Alertes sur le téléphone
Dans l'appli MT5, copier le MetaQuotes ID (Paramètres), puis le coller sur l'ordinateur : Outils > Options > Notifications.

## À savoir
- Ordinateur allumé et MetaTrader ouvert. Le stop est placé chez le courtier : il reste actif si l'ordinateur s'éteint.
- Les prix, frais et financement de nuit (swap) du courtier changent les résultats. Les regarder avec le Testeur de stratégie (Ctrl+R).
- Coupe-circuit à -25 % : le robot ne retrade plus. Pour repartir, supprimer les variables `BTD_...` (Outils > Variables globales).

## Vérification faite
Logique exécutée dans une fausse plateforme C++ sur les bougies 4 h de 2017 à 2026 : 84 opérations sur 84 identiques au bot Python (hors frais).
Non testé dans le vrai MetaTrader 5 : pas de compilation MetaEditor ici.
