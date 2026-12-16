# Validation Telegram : Envoyer / Modifier / Ignorer (plan de construction, 16/12/2026)

## Le parcours de l'agent
1. Un acheteur écrit → l'IA rédige la réponse.
2. Telegram : la réponse + 3 boutons **✅ Envoyer**, **✏️ Modifier**, **🗑 Ignorer**.
3. ✅ → le mail part depuis la boîte de l'agence, en réponse au mail de l'acheteur (nécessite la boîte mail connectée à Make).
4. ✏️ → le bot demande « Qu'est-ce qu'il faut changer ? » → l'agent tape ses consignes → l'IA réécrit → nouvelle version avec les 3 boutons (boucle illimitée).
5. 🗑 → rien ne part, le message est marqué « Ignoré ».

## Architecture Make (2 scénarios + 1 data store)
**Data store « Demandes en attente »** (clé = identifiant de la demande) :
- email_acheteur, sujet, message_id (pour répondre dans le fil), texte_original (mail acheteur), brouillon_actuel, statut (attente / modification / envoyé / ignoré).

**Scénario A : Réception** (le scénario actuel, modifié)
Mailhook → Gemini (rédaction, prompt v2) → Data store (enregistre la demande) → Telegram « Envoyer un message » avec boutons sous le message.

**Scénario B : Réactions de l'agent** (déclenché à chaque appui sur un bouton ou message tapé)
Telegram « Surveiller les mises à jour » → aiguillage :
- Bouton ✅ → lit la demande → envoie la réponse par mail → statut « envoyé » → Telegram « ✅ Envoyé à [acheteur] ».
- Bouton ✏️ → statut « modification » → Telegram « Qu'est-ce qu'il faut changer ? » (réponse forcée au message).
- Message texte de l'agent (en réponse) → lit la demande en modification → Gemini (prompt de modification ci-dessous) → met à jour le brouillon → renvoie la nouvelle version avec les 3 boutons.
- Bouton 🗑 → statut « ignoré » → Telegram « Ignoré, rien n'est parti ».

## Prompt de modification (Gemini)
```
Tu es l'assistant d'une agence immobilière à Bordeaux. Un agent de l'agence te demande de modifier une réponse que tu as rédigée pour un acheteur.

Règles :
- Applique TOUTES les consignes de l'agent, exactement comme il les a formulées. Ses consignes priment sur tout le reste.
- Ne change rien d'autre que ce qu'il demande : garde le même ton, la même structure et la même signature.
- N'ajoute aucune information (date, horaire, prix, surface, disponibilité, caractéristique du bien) que l'agent n'a pas donnée ou qui n'est pas dans l'email de l'acheteur.
- Si une consigne de l'agent n'est pas claire, applique l'interprétation la plus simple et la plus prudente.
- 6 lignes maximum, ton chaleureux et professionnel.
- Réponds uniquement avec le texte final de la réponse, sans commentaire.

Email de l'acheteur :
{{email_acheteur}}

Réponse actuelle :
{{brouillon_actuel}}

Consignes de l'agent :
{{consignes}}
```

## Points à valider en test
- Boutons sous le message Telegram (réponse aux clics) : à tester.
- Envoi du mail en réponse dans le même fil (Gmail) : à tester.
- Consommation d'opérations par demande : à mesurer (estimation 5 à 10 selon le nombre de modifications).
- Une seule surveillance par bot Telegram : le scénario B doit être le seul à « écouter » le bot.

---

# Prêt à construire (préparé le 16/12 après-midi, pour ce soir)

## Point critique découvert : l'adresse de l'acheteur
Les portails (Leboncoin, SeLoger, Bien'ici…) envoient souvent les demandes depuis une adresse « no-reply », avec les coordonnées de l'acheteur DANS le texte (ou en « Reply-To »). Si le bouton ✅ répond à l'expéditeur, le mail peut partir dans le vide.
→ L'IA doit aussi EXTRAIRE l'email de l'acheteur. Si elle n'en trouve pas : pas de bouton ✅, message « Pas d'adresse acheteur trouvée, réponds depuis le portail ».
(À vérifier sur de vrais mails de portails chez la 1re agence. Confiance moyenne sur le format exact de chaque portail.)

## Prompt de rédaction v3 (sortie structurée)
```
Tu es l'assistant d'une agence immobilière à Bordeaux. Tu rédiges une réponse à un email reçu, que l'agent relira avant envoi.

Réponds UNIQUEMENT avec un objet JSON valide, sans texte autour, au format :
{"pertinent": true, "email_acheteur": "", "prenom": "", "bien": "", "reponse": ""}

Règles :
- "pertinent" vaut false si l'email n'est pas une demande d'un acheteur ou d'un locataire au sujet d'un bien. Dans ce cas, laisse les autres champs vides.
- "email_acheteur" : l'adresse email de la personne qui fait la demande, trouvée dans le texte ou dans l'expéditeur. N'utilise jamais une adresse contenant "noreply", "no-reply" ou "ne-pas-repondre". Si tu n'en trouves pas, laisse vide. N'invente jamais d'adresse.
- "prenom" : le prénom de la personne si tu le connais, sinon vide.
- "bien" : le bien concerné en quelques mots.
- "reponse" : la réponse à envoyer, avec ces règles :
  - Commence par "Bonjour" suivi du prénom de la personne si tu le connais.
  - Remercie en une phrase en citant le bien concerné.
  - Si la personne propose un jour ou un moment pour visiter, reprends exactement sa proposition et indique que l'agent la confirmera. N'invente jamais de date, d'horaire, de prix, de surface ou de disponibilité.
  - Pose une seule question de qualification : a-t-elle déjà un accord de financement ou un apport ?
  - Ton chaleureux et professionnel, 6 lignes maximum, pas de formule robotique comme "un agent va revenir vers vous".
  - Termine par : "Bien cordialement," puis à la ligne la signature de l'agence : {{SIGNATURE_AGENCE}}

Voici l'email reçu :
```

## Boutons Telegram (champ « Reply markup » du module Envoyer un message)
`ID` = identifiant court de la demande (horodatage en secondes, ex. 1797400000). Limite Telegram : 64 caractères par bouton.
```
{"inline_keyboard":[[{"text":"✅ Envoyer","callback_data":"ok:ID"},{"text":"✏️ Modifier","callback_data":"mod:ID"},{"text":"🗑 Ignorer","callback_data":"ign:ID"}]]}
```

## Textes exacts envoyés par le bot
- Nouvelle demande : « 📩 Nouvelle demande : [bien] » + saut de ligne + la réponse proposée + « 👉 Envoyer, modifier ou ignorer ? »
- Après ✅ : « ✅ Envoyé à [email acheteur]. »
- Après ✏️ : « ✏️ Qu'est-ce qu'il faut changer ? Écris-le simplement (ex. : propose plutôt jeudi 18h). »
- Après les consignes : « 🔄 Nouvelle version : » + la réponse modifiée + les 3 boutons.
- Après 🗑 : « 🗑 Ignoré, rien n'est parti. »
- Pas d'adresse acheteur : « ⚠️ Je n'ai pas trouvé l'adresse de l'acheteur. Copie la réponse et envoie-la depuis le portail. »

## Data store « Demandes en attente »
Champs : id (clé), email_acheteur, sujet, email_original, brouillon, statut.
Enregistrement spécial clé `modif_CHATID` → id de la demande en cours de modification (permet à l'agent d'écrire ses consignes sans « répondre » au message).

## Scénario B : aiguillage
1. Telegram : surveiller les mises à jour (seul scénario qui « écoute » le bot).
2. Si clic bouton (`callback_data` commence par ok/mod/ign) → découper `action:ID` → lire la demande ID.
   - ok → envoyer le mail (Gmail/Outlook de l'agence) à email_acheteur, objet « Re: » + sujet, texte = brouillon → statut envoyé → message ✅.
   - mod → statut modification + enregistrer `modif_CHATID` = ID → message ✏️.
   - ign → statut ignoré → message 🗑.
   - Toujours : répondre au clic (enlève le sablier sur le bouton).
3. Si message texte → lire `modif_CHATID` → s'il existe : lire la demande → Gemini (prompt de modification) → mettre à jour le brouillon → supprimer `modif_CHATID` → message 🔄 + boutons.

## Ordre de construction ce soir (Make reconnecté)
1. BOS : lire le scénario actuel et vérifier les modules Telegram/Gmail disponibles (boutons, réponse au clic, envoi en réponse).
2. BOS : créer le data store.
3. BOS : créer une COPIE du scénario actuel (on ne casse pas la démo qui marche) avec le prompt v3 + enregistrement + boutons.
4. BOS : créer le scénario B.
5. Lenny : connecter son Gmail dans Make (pour l'envoi), 2 min.
6. Test 1 : mail TESTBOS → boutons → ✅ → le mail arrive chez Lenny.
7. Test 2 : ✏️ → « propose plutôt jeudi 18h » → nouvelle version correcte.
8. Test 3 : un mail de pub → pas de réponse proposée.
9. Si tout passe : nouvelle vidéo démo (10/10).

## Mails de test prêts (envoyés par BOS ce soir, avec ton accord)
- TESTBOS Visite appartement Chartrons : acheteur direct, propose samedi matin.
- TESTBOS Nouveau contact SeLoger : format portail, expéditeur fictif « no-reply », coordonnées de l'acheteur dans le texte (adresse = la tienne, pour que la réponse te revienne).
- TESTBOS Offre partenariat : faux démarchage commercial → doit être ignoré.
