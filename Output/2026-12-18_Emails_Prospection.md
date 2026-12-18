# Emails de prospection — Tri des demandes de devis (artisans terrassement / piscine / paysage, Gironde)

> Objectif de ces emails : VALIDER le problème (curieux / prêt refusé / budget trop court) et trouver 2 testeurs gratuits. Pas vendre.
> Règles : < 120 mots, jamais le mot « IA », une seule question, possibilité de dire non (prospection B2B : lien avec le métier du destinataire + moyen de refuser).

## Email 1 — Premier contact (inconnu)
**Objet :** Vos devis pour des clients pas sérieux

Bonjour [Prénom],

Je m'appelle Lenny, je suis en Gironde et je travaille sur un service pour les entreprises de terrassement et de piscine.

Une question rapide : combien de devis faites-vous chaque mois pour des clients qui ne donnent jamais suite (curieux, prêt refusé, budget trop juste) ?

Je mets en place un système simple : avant que vous vous déplaciez, le client répond à 4 questions (budget, financement, permis, date de démarrage). Vous recevez un résumé et vous savez tout de suite si le projet est sérieux.

Je cherche 2 entreprises en Gironde pour le tester gratuitement pendant 1 mois. Ça vous intéresse ?

Lenny
[téléphone]

PS : si ce n'est pas un sujet pour vous, répondez juste « non » et je ne vous recontacte pas.

## Email 2 — Relance (4 jours après, sans réponse)
**Objet :** Re: Vos devis pour des clients pas sérieux

Bonjour [Prénom],

Je me permets de relancer mon message. Une réponse en un mot m'aiderait déjà beaucoup : les devis faits pour des clients qui ne donnent jamais suite, c'est un problème chez vous, oui ou non ?

Merci,
Lenny

## Email 3 — Recommandation (contact donné par le père)
**Objet :** De la part de [Prénom du père] (AF Terrassement)

Bonjour [Prénom],

[Prénom du père] d'AF Terrassement m'a donné votre contact. Je travaille sur un système qui trie les demandes de devis avant le déplacement : le client répond à 4 questions (budget, financement, permis, date), et vous savez s'il est sérieux avant de bouger.

Je cherche 2 entreprises pour le tester gratuitement pendant 1 mois. Je peux vous appeler 10 minutes cette semaine pour vous montrer ?

Lenny
[téléphone]

## Prompt réutilisable (pour personnaliser chaque email)
```
Tu es expert en prospection B2B pour artisans du BTP en France.
Rédige un email de premier contact pour :
- Entreprise : [nom]
- Métier : [terrassement / piscine / paysagiste / maçon]
- Ville : [ville]
- Détail trouvé sur sa fiche Google ou son site : [ex. « 12 avis, fait des piscines coque »]

Le service proposé : avant que l'artisan se déplace pour un devis, le client répond automatiquement à 4 questions (budget, financement, permis, date de démarrage) et l'artisan reçoit un résumé qui dit si le projet est sérieux.

Contraintes :
- Moins de 120 mots, vouvoiement, ton simple et direct, comme un artisan parle.
- Ne jamais utiliser le mot « IA » ni de jargon tech.
- Mentionner le détail personnalisé dans la 1re phrase.
- Une seule question claire à la fin.
- Proposer un test gratuit d'1 mois pour 2 entreprises.
- Finir par : « Si ce n'est pas un sujet pour vous, répondez juste « non » et je ne vous recontacte pas. »
- Signer : Lenny, [téléphone].
- Ne rien inventer (aucun chiffre, aucun client, aucun résultat).
Donne 2 objets d'email au choix.
```
