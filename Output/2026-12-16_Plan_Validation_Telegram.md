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
