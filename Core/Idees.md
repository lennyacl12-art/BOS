# Idées d'amélioration (BOS)

Rituel : chaque jour à 19h, BOS prépare 5 idées classées par impact (clients / offre / rentabilité). Lenny dit « alors » → BOS les présente. Rien n'est lancé sans son accord.

## 16/12 — 19h : 5 idées du jour (classées par impact)
Contexte du jour : 31 mails délivrés (vagues 1-3), 0 réponse à J+1/J+2. C'est encore tôt (les relances font souvent une bonne part des réponses), mais tout repose sur UN seul canal.

### 1. Prospection en personne + appel (clients) — renforcée par le 0/31
- Quoi : passer dans 4-5 agences proches déjà contactées (créneau 13h30-15h30), démo 30 s sur le téléphone ; ou appeler celles qui sont loin.
- Pourquoi : petites agences de quartier = patron sur place ; un humain + une démo en direct convainc plus qu'un mail parmi 50. Raisonnement, non mesuré.
- Coût : 0 €, ~1 h. Impact : 1er RDV/test possible dès la semaine prochaine. Confiance : moyenne-bonne.
- BOS : trajet optimisé, texte d'entrée de 20 s, réponses aux objections. Lenny : y aller.

### 2. Démo personnalisée sur une VRAIE annonce de chaque agence (clients)
- Quoi : pour chaque agence relancée, BOS prend une annonce publique de son site, écrit une demande d'acheteur fictive sur CE bien, passe le tout dans l'IA, et joint la capture « voilà ce que votre agence aurait répondu » à la relance (envoyée à l'agence seulement, jamais publiée).
- Pourquoi : une démo sur son propre bien est beaucoup plus parlante qu'une démo générique ; c'est la personnalisation que les autres prestataires ne font pas à la main.
- Coût : 0 €, ~5 min/agence pour BOS, 0 pour Lenny. Impact : meilleur taux de réponse aux relances (non chiffrable avant test). Confiance : moyenne.
- BOS : tout. Lenny : dire « envoie ». (Les sites de 12 agences de la vague 2 sont accessibles depuis BOS.)

### 3. Rapport de valeur automatique chaque lundi (offre + rétention)
- Quoi : chaque lundi, l'agent reçoit sur Telegram : « Cette semaine : X demandes, dont Y le soir ou le week-end, Z vendeurs, réponse prête en moins d'une minute. »
- Pourquoi : l'agence VOIT ce que l'outil lui rapporte → elle ne résilie pas et le passage de 290 à 590 € se justifie tout seul. Rend aussi la fin du test gratuit facile (« voilà vos chiffres de 2 semaines »).
- Coût : 0 € (compteur dans le data store Make), ~1 h de construction BOS. Impact : rétention + conversion test → payant. Confiance : moyenne-bonne.
- BOS : construit. Lenny : rien.

### 4. Installation standard en 30 minutes (rentabilité)
- Quoi : transformer la répétition du 15/12 en modèle prêt à cloner (scénario Make + consignes IA + fiche d'installation) : pour un nouveau client, on ne change que le nom de l'agence, la signature et les adresses.
- Pourquoi : la marge dépend surtout du temps passé par client. Coûts techniques estimés faibles (forfait Make ~10 €/mois par client si besoin, Gemini payant à l'usage — à vérifier sur leurs sites) face à 290-590 €/mois.
- Coût : ~1 h BOS + 30 min Lenny. Impact : chaque client rapporte presque tout son abonnement ; permet d'en gérer 10+ en 5-10 h/semaine. Confiance : bonne sur le principe, coûts exacts à vérifier.
- BOS : prépare le modèle. Lenny : un test de clonage.

### 5. Apporteurs d'affaires locaux (clients, plus tard)
- Quoi : proposer à des gens qui voient des agences toutes les semaines (courtiers en crédit, diagnostiqueurs, photographes immo) une commission (ex. 1 mois d'abonnement) par agence signée grâce à eux.
- Pourquoi : ils ont la confiance des agences ; une recommandation vaut mieux que 10 mails.
- Coût : 0 € tant que rien n'est signé. Impact : potentiellement fort mais lent à mettre en place. Confiance : faible-moyenne (à tester après le 1er client, avec une preuve à montrer).
- BOS : liste + message. Lenny : 1-2 appels.

Recommandation : n°1 (le plus gros levier, seul ce que BOS ne peut pas faire), puis n°2 dès les relances du 18/12.

## 16/12 (après-midi) — idée proposée en avance
- **Prospection en personne** : passer dans 4-5 agences proches déjà contactées par mail, créneau 13h30-15h30, démo 30 s sur le téléphone. Coût 0 €, ~1 h. Raisonnement : petites agences locales, contact humain > cold email (confiance moyenne-bonne, non mesuré). BOS : trajet + texte d'entrée ; Lenny : y aller. Statut : proposée, en attente de réponse.

## 16/12 (soir) — Menu de services futurs (idée « appli » de Lenny)
- Décision BOS : pas d'appli maintenant (0 client ; audit de sécurité Google pour l'accès Gmail coûteux ; l'avantage, c'est le « fait pour vous »).
- La liste devient un menu d'options à vendre en plus, une fois les premiers clients installés. Top 3 pour les agences : journal des demandes dans Google Sheets ; rédaction d'annonces à partir de notes ; demandes d'avis Google après une vente.

## 16/12 (soir) — 10 idées de contenus Instagram (100 premiers clients)
1. Écran partagé « 21h19 » : la demande arrive, la réponse est prête.
2. « Envoyez-moi une annonce en commentaire » → démo personnalisée en DM (à faire en premier).
3. Le mail vendeur = un mandat à ne pas rater.
4. Carrousel : 3 mails du soir, 3 réponses.
5. Répondre entre deux visites, depuis le téléphone.
6. Série objections (« ça fait robot », « mes données », « j'ai déjà un logiciel »).
7. Carrousel avant / après (réponse tardive vs réponse en 1 min).
8. « J'ai 17 ans, je construis ça » (en public, sans visage).
9. Questions-réponses en story.
10. Journal d'un test de 2 semaines (avec accord de l'agence, chiffres réels uniquement).
Statut : en attente. Lenny a-t-il un compte Instagram ? La relance du 18/12 reste prioritaire.

## 17/12 — Sellbird (ex-Harvey), agent de prospection open source
- Vu dans une vidéo TikTok envoyée par Lenny. Source vérifiée : github.com/ethanplusai/sellbird (AGPL-3.0, Python 3.11+, tourne sur la machine de l'utilisateur, via Claude Code sur un abonnement Claude Pro/Max ou Codex).
- Trouve des entreprises (OpenStreetMap gratuit), lit leur site, trouve le décideur, vérifie l'email, écrit et envoie des cold emails, gère les réponses. Rien ne part sans validation par défaut.
- Coûts annoncés par le README : abonnement Claude, boîte d'envoi (~7 $/mois Google Workspace) sur un domaine séparé, warmup conseillé.
- Décision BOS : PAS MAINTENANT. Le goulot n'est pas le volume d'envoi (31 emails, 0 réponse) mais le message/l'offre. Automatiser un message non validé = brûler les prospects et le domaine. À reconsidérer quand un message obtient des réponses positives. Support Windows non vérifié.
