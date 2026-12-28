# Alia — mode d'emploi pour BOS

Application privée de Lenny (artifact, slug `f2bba8a3-d89a-46e9-8bcb-a081526bac3e`, https://claude.ai/artifact/WyUZfxcsxCqQLFhcBypFws). Installable sur Windows depuis l'application Claude.

- `index.html` : toute l'application. `ecoute.ps1` : script d'écoute, **recopié dans index.html** (constante `SCRIPT`). Modifier les deux ensemble.
- `donnees.json` : exemple de données pour les tests. Les vraies sont dans la base de l'artifact.

## Données (base de l'artifact)
- `rapport/actuel` : chiffres et textes du rapport. `rapport/agences` : domaines et adresses surveillés dans Gmail. `rapport/retour` : action marquée « C'est fait ». `sons/<empreinte>` : sons déposés par BOS (voir Voix).
- `demandes/*` : ce que Lenny confie à Claude (`etat` : `a-faire` puis `repondu`, avec `reponse` et `lu: false`).
- Visites du site : lire STATS_CLE chez Netlify (manage-env-vars, projet reponse-acheteurs), puis `/stat?cle=…`. Additionner les jours à partir du 28/12/2026 (le 27 = nos tests). Ne jamais écrire la clé dans le dépôt, le chat ou la base. Le compteur ne distingue pas les visites de Lenny de celles des prospects.

## Règles de sécurité (ne pas retirer)
- Accès complet au PC et recherche web automatique sont interdits ensemble par la plateforme. Ne pas contourner (pas de téléchargement de pages par PowerShell).
- Lecture refusée : mots de passe, clés, AppData, dossiers Windows. Clés et IBAN masqués avant envoi à Claude.
- Déplacer, mettre à la corbeille, commande Windows, site hors liste : bouton « Autoriser » obligatoire.
- L'écoute de « Coucou Alia » se fait sur le PC (reconnaissance vocale de Windows), aucun son envoyé sur internet. Seuil de confiance 0,7, dernier score dans `AppData\Local\Alia\score.txt`.

## Modifier l'application
Chaque nouvelle version redemande à Lenny l'accès au PC : regrouper les changements. Tester en local (rapport, conversation, garde-fous, téléphone), puis publish_files avec la version en cours.

## Vérifié sur le vrai PC (27/12, dit par Lenny)
Installation, accès au PC, clé Google acceptée, « Coucou Alia » ouvre Alia. Pas confirmé : lecture automatique du rapport au réveil, réponse parlée avec la voix 9, ouverture des applications.

## Conversation à la voix (demande de Lenny du 27/12)
- « Coucou Alia », même appli fermée (PC allumé, session ouverte) : `ecoute.ps1` ouvre l'appli, elle dit « Coucou Lenny, je t'écoute. », puis écoute, répond et écoute à nouveau. Elle ne lit plus le rapport au réveil : il faut dire « fais mon rapport » ou cliquer.
- Bouton « Parler » : même conversation. Fin de phrase détectée après 1,4 s de silence, arrêt après 9 s sans voix, bouton « Arrêter ».
- Micro : celui de Windows (`voix.ps1 -Ecoute`, winmm), car celui de la page peut être refusé dans l'appli. Celui de la page reste en secours (`-Transcris`). Transcription par Google avec la clé de Lenny, modèles flash-lite. Rien n'est envoyé si personne ne parle.
- Diagnostic : la base `rapport/diagnostic` garde les 60 dernières étapes techniques (sans les paroles). **Le lire en premier quand Lenny dit que la voix ne marche pas.**
- Fichiers du PC : dossier `~/.alia`, plus jamais AppData. Le diagnostic du 27/12 (19 h 02) a montré qu'il ne restait dans AppData que les scripts écrits par l'appli : clé, sons et état écrits par PowerShell avaient disparu (cause exacte inconnue). PowerShell chiffre la clé et la rend, l'appli l'écrit, puis `-Etat` vérifie qu'elle se relit.
- Internet (demande du 27/12) : `voix.ps1 -Net`, trois sources gratuites et fixes : Open-Meteo, Google Actualités (titres seulement), Wikipédia. Ne pas ajouter d'autre adresse sans accord. La recherche Google intégrée à Gemini n'est pas gratuite avec sa clé (erreur 429).
- Mémoire : `rapport/memoire` (60 derniers messages, 80 faits), outils « retenir » et « oublier ». Sa connaissance du business : `rapport/contexte` (copie dans `contexte.json`), à mettre à jour quand l'offre change.
- Pas testé sur le vrai PC : micro de Windows. Météo et Wikipédia testés avec des réponses simulées (limite atteinte depuis l'adresse de Claude).

## Voix : n° 9, la seule (Lenny, 27/12 : « je veux qu'elle garde la même voix », « supprime les autres voix »)
- **Alia ne parle jamais avec une autre voix.** Sans son disponible, elle affiche le texte sans parler et écrit la raison en haut. Ne jamais remettre de voix de secours (Claude, navigateur, Windows).
- **Avant de changer un texte lu (`dit`, `avenirDit`, chiffres, `site.dit`, `fuite`), BOS prépare le son puis écrit les deux.** C'est l'oubli de cette étape qui a fait revenir l'ancienne voix le 27/12.
- Aoede (Gemini TTS), hauteur x1,14, silences de 0,24 s au plus, sans consigne de ton. « Halia » empêche la liaison « c'est-t-Alia ».
- Quatre sons : accueil / mails / suite (site, objectif, à venir) / action du jour. Pas de compte à rebours ni de date du jour dans les textes lus.
- Fabriquer un son : couper le scénario Make 9216942, allumer 9241092, lancer (`texte`, `voix` = Aoede, `modele`), couper 9241092, **rallumer 9216942**, récupérer le wav dans le mail, mettre le mail à la corbeille. Puis `node voix/prepare.cjs plan.json dossier` et déposer chaque fichier dans la base sous `sons/<empreinte>` (db_write_files, 256 Ko au plus). Pas de nouvelle version, donc Windows ne redemande rien.
- Modèles vérifiés le 27/12, même voix : gemini-3.8-flash-tts, 3.8-flash-lite-tts, 3.1-flash-tts-preview, 2.5-flash-preview-tts (ressemblance 0,88 à 0,94 ; autres voix : 0,78 à 0,86).
- Conversation et textes sans son : `voix.ps1` (recopié dans index.html, `VOIXPS`) appelle Google depuis le PC avec la clé de Lenny (chiffrée, `AppData\Local\Alia\voix.key`). Morceaux de 384 Ko, car l'appli refuse les gros fichiers (limite exacte inconnue). Seule adresse : generativelanguage.googleapis.com, ne jamais l'élargir.
- Quota gratuit : 3 par minute et par modèle, 10 par jour pour gemini-3.8-flash-tts (relevé le 28/12, les autres modèles non mesurés), remise à zéro vers 9 h. Rapport, conversations et sons de BOS puisent dans le même quota si la clé est la même que dans Make.
- Le grésillement de fin des fichiers Google est leur signature : `sonPur` ne garde que le son.
- Réveil sans clic : `voix.ps1 -Joue` joue le son par Windows. **Pas encore confirmé sur le vrai PC : un son fabriqué avec la clé de Lenny.**


## Vitesse des réponses (27/12)
- Relevé sur le PC de Lenny : ouverture du micro 2 à 3 s, écriture de ses paroles 1,9 s, réflexion et voix ensemble environ 19 s, réponse lue comprise.
- `voix.ps1 -Service` reste ouvert pendant qu'Alia est ouverte (`E` = écoute, `D <base64>` = parle) : PowerShell n'est plus relancé à chaque étape. Le silence de fin passe de 1,4 à 0,9 s.
- La voix 9 est jouée au fil de l'eau (`streamGenerateContent`, `fluxeur` dans la page). La signature C2PA de fin doit rester coupée, sinon elle grésille. Repli : l'ancien `-Fais`.
- Le diagnostic note « réponse prête » et « premier mot » : l'écart est le temps de la voix, le reste est la réflexion.
- Non vérifié : le vrai flux de Google (documentation inaccessible d'ici, essais faits avec une imitation).
