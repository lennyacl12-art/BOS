# Fiche d'installation client — Assistant réponses acheteurs

## AVANT l'appel (30 min, BOS + Lenny)
1. Récupérer les infos de l'agence (nom, signature, adresse mail qui reçoit les demandes, messagerie Gmail/Outlook, portails, créneaux de visite, adresse où recevoir les réponses à valider).
2. Make : dupliquer le scénario démo → renommer « [Agence] » → le module Webhooks crée une NOUVELLE adresse mailhook (une par agence).
3. BOS rédige le prompt Gemini personnalisé (nom, signature, créneaux, ton). Lenny le colle dans le module Gemini.
4. Module de sortie : envoi de la réponse à valider vers l'email de l'agence (pas Telegram pour les clients).
5. Test interne : envoyer une fausse demande à la nouvelle adresse → vérifier la réponse.

## PENDANT l'appel (15 min) — script
« Bonjour [Prénom], c'est Lenny. Merci de prendre ce moment. On va faire 3 choses : ajouter une règle de transfert dans votre messagerie, faire un test, et c'est terminé. Vous êtes devant votre ordinateur ? »

### Si Gmail
1. Roue dentée en haut à droite → « Voir tous les paramètres ».
2. Onglet « Transfert et POP/IMAP » → « Ajouter une adresse de transfert » → coller l'adresse mailhook que je vous envoie par mail.
3. Gmail envoie un code de confirmation à cette adresse → Lenny le récupère dans Make (historique d'exécution du scénario) et le dicte.
4. Onglet « Filtres et adresses bloquées » → « Créer un filtre » → dans « De » : les expéditeurs des portails (ex. seloger, leboncoin) → « Créer un filtre » → cocher « Transférer à » → choisir l'adresse mailhook → « Créer un filtre ».
   (On ne transfère QUE les demandes d'acheteurs, pas toute la boîte.)

### Si Outlook / Microsoft 365
1. Paramètres (roue dentée) → Courrier → Règles → « Ajouter une règle ».
2. Condition : « De » contient seloger / leboncoin… → Action : « Transférer à » → adresse mailhook → Enregistrer.
3. ⚠️ Beaucoup de comptes pro Microsoft 365 bloquent le transfert vers l'extérieur par défaut. Si le test ne passe pas : l'agence demande à son prestataire informatique d'autoriser le transfert, ou plan B à préparer par BOS.

### Test (le moment « waouh »)
« Envoyez-vous un faux message d'acheteur depuis votre téléphone, sur votre adresse pro. » → 30 s → la réponse prête arrive. « Vous voyez, à 21h ce serait pareil. »

### Clôture
« Pendant 2 semaines, chaque demande vous arrivera avec sa réponse prête. Je vous appelle dans 3 jours pour ajuster le ton si besoin. »

## APRÈS
- J+3 : appel/email d'ajustement (BOS rédige).
- J+10 : bilan + proposition d'abonnement (BOS prépare, prix à fixer avant).
- Ne jamais : demander un mot de passe, envoyer quoi que ce soit à un acheteur sans validation de l'agence.
