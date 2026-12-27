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

## Vérifié sur le vrai PC (27/12, dit par Lenny)
Installation, accès au PC, clé Google acceptée, « Coucou Alia » ouvre Alia. Pas confirmé : lecture automatique du rapport au réveil, réponse parlée avec la voix 9, ouverture des applications.

## Voix : n° 9, choisie par Lenny le 27/12
- Aoede (Gemini TTS), hauteur x1,14, silences de 0,24 s au plus (0,4 s entre deux parties), sans consigne de ton. Texte à prononcer : « Halia » pour éviter la liaison « c'est-t-Alia » (fonction `prononce`).
- Trois sons par rapport : accueil / mails (prospection, réponses) / suite (site, objectif, à venir, action). Un son n'est refait que si son texte change : ne pas mettre de compte à rebours ni de date du jour dans les textes lus.
- Sons livrés : `sons/*.mp3`, reconnus par l'empreinte du texte (constante `PRETS`). Pour en refaire : générer avec le scénario Make 9241092 (couper 9216942 pendant ce temps, puis le rallumer), écrire un plan, lancer `voix/prepare.cjs plan.json`.
- Autres textes et conversation : `voix.ps1` (**recopié dans index.html**, constante `VOIXPS`) appelle Google depuis le PC de Lenny avec sa clé, saisie dans Alia et chiffrée par Windows (`AppData\Local\Alia\voix.key`). Seule adresse appelée : generativelanguage.googleapis.com. Ne jamais élargir ce script à d'autres sites.
- Limites gratuites vues le 27/12 pour gemini-3.8-flash-tts : 3 par minute, 10 par jour, remise à zéro à 9 h (Paris). Ensuite le script essaie les autres modèles « flash tts » (même voix demandée, ressemblance non vérifiée), puis l'ancienne voix de Claude.
- Vitesse mesurée : 54 s de son en 20 s.
- Réveil sans clic : si le navigateur refuse le son, `voix.ps1 -Joue` le joue par Windows.
- Testé : vrai serveur Google avec une fausse clé (refus bien compris), faux serveur pour le reste, application dans Chromium. Sur le PC de Lenny (27/12) : script autorisé par Windows, clé acceptée par Google et enregistrée. **Pas encore vu chez lui : un son fabriqué avec sa clé.**

## Historique des essais de voix
- Lenny n'aime pas les voix du 27/12 : il veut une femme, voix mielleuse, réaliste, fluide. En français, les 4 voix de Claude se ressemblent presque toutes, et la 5e est la voix robotique de Windows.
- Remplaçante : modèle Supertonic 3 (licence OpenRAIL-M), calculé sur le PC, gratuit et sans quota. Écoute envoyée : `Alia_5_voix.mp4`. Numéro de la vidéo -> index du modèle : 1 = 4 (F5), 2 = 0 (F1), 3 = 3 (F4), 4 = 1 (F2), 5 = 2 (F3). Réglages de l'écoute : 10 étapes, vitesse 0,93, graves +2,5 dB à 220 Hz, aigus -2,5 dB à 5500 Hz.
- `voix/voix.js` : moteur (Web Worker, onnxruntime-web 1.31.1). Fichiers du modèle non mis dans le dépôt (145 Mo) : paquets npm @3sln/donki-lle-voice-multi, -2 et -3 (0.1.1), à assembler avec `voix/assemble.py`, puis à couper en morceaux de 30 Mo (`split`).
- Mesuré dans Chromium, un seul coeur : 5,5 s de son demandent 4,6 s de calcul (5 étapes) ou 8,5 s (10 étapes). Donc préparer le rapport à l'avance et garder les sons, et utiliser 2 moteurs en parallèle pour la conversation.
- Écrire les nombres en toutes lettres avant de les donner au modèle.
- Référence donnée par Lenny : l'assistante « Nia » du TikTok de @sachabsn (« exactement la même voix, la même fluidité »). Mesures : 225 Hz, 19,4 caractères/s, presque aucune pause, intonation régulière. Comparée à 14 voix (5 Supertonic, 1 Kokoro, 8 Gemini) : ressemblance 0,63 à 0,72, contre 0,95 entre ses deux moitiés. Aucune ne ressort, donc origine inconnue. On ne copie pas la voix depuis la vidéo (propriétaire inconnu) : demander au créateur laquelle c'est.
- 2e écoute : `Alia_voix_6_a_9.mp4`. 6 = moitié F1 + moitié F4, hauteur x1,12 ; 7 = F2, hauteur x1,06 ; 8 = Gemini Leda ; 9 = Gemini Aoede (scripts fluide.py et essai_fluide.py). Les premières voix étaient trop lentes : garder silences de 0,20 s au plus.
- Gemini gratuit (vérifié le 27/12) : 3 demandes par minute, 10 par jour (7 utilisées le 27/12). Make gratuit : 2 scénarios actifs, donc pas de 3e pour la voix. Il faudrait que Lenny saisisse sa clé sur son PC (jamais dans le chat).
