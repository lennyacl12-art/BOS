# Alia — mode d'emploi pour BOS

Application privée de Lenny (artifact, slug `f2bba8a3-d89a-46e9-8bcb-a081526bac3e`, https://claude.ai/artifact/WyUZfxcsxCqQLFhcBypFws). Installable sur Windows depuis l'application Claude.

- `index.html` : toute l'application. `ecoute.ps1` : script d'écoute, **recopié dans index.html** (constante `SCRIPT`). Modifier les deux ensemble.
- `donnees.json` : exemple de données pour les tests. Les vraies sont dans la base de l'artifact.

## Données (base de l'artifact)
- `rapport/actuel` : chiffres et textes du rapport. `rapport/agences` : domaines et adresses surveillés dans Gmail. `rapport/retour` : action marquée « C'est fait ». `rapport/reglages` : voix choisie.
- `demandes/*` : ce que Lenny confie à Claude (`etat` : `a-faire` puis `repondu`, avec `reponse` et `lu: false`).
- Visites du site : lire STATS_CLE chez Netlify (manage-env-vars, projet reponse-acheteurs), puis `/stat?cle=…`. Additionner les jours à partir du 28/12/2026 (le 27 = nos tests). Ne jamais écrire la clé dans le dépôt, le chat ou la base. Le compteur ne distingue pas les visites de Lenny de celles des prospects.

## Règles de sécurité (ne pas retirer)
- Accès complet au PC et recherche web automatique sont interdits ensemble par la plateforme. Ne pas contourner (pas de téléchargement de pages par PowerShell).
- Lecture refusée : mots de passe, clés, AppData, dossiers Windows. Clés et IBAN masqués avant envoi à Claude.
- Déplacer, mettre à la corbeille, commande Windows, site hors liste : bouton « Autoriser » obligatoire.
- L'écoute de « Coucou Alia » se fait sur le PC (reconnaissance vocale de Windows), aucun son envoyé sur internet. Seuil de confiance 0,7, dernier score dans `AppData\Local\Alia\score.txt`.

## Modifier l'application
Chaque nouvelle version redemande à Lenny l'accès au PC : regrouper les changements. Tester en local (rapport, conversation, garde-fous, téléphone), puis publish_files avec la version en cours.

## Pas encore testé sur le vrai PC
Installation, reconnaissance de « Coucou Alia », voix, ouverture des applications.
