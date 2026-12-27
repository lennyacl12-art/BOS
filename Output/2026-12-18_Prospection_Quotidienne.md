# Prospection email quotidienne — règles (accord de Lenny du 18/12 : « envoyer à autant d'agences que possible, légalement, sans spam, tous les jours »)

## Volume
- 20 nouvelles agences par jour au maximum, depuis le Gmail perso, relances comprises dans ce plafond. Au-delà, le compte risque d'être filtré en spam, et tous les mails futurs avec lui (y compris les réponses aux clients).
- Pour monter à 50+/jour : un domaine séparé + une boîte pro + un échauffement progressif. C'est payant, donc ça demande l'accord de Lenny.

## Horaires (raisonnement, non mesuré)
- On envoie du mardi au vendredi. Le lundi est exclu : beaucoup d'agences sont fermées ou ouvrent l'après-midi (constat fréquent, non vérifié agence par agence). Le samedi aussi : c'est le jour des visites.
- 2 lots de 10 : vers 8h50 et vers 9h45, 30 à 60 s entre deux mails. Le mail arrive en haut de la boîte au moment où l'agent ouvre ses mails au bureau, avant de partir en visite l'après-midi.
- Pas d'envoi les 24, 25, 28, 29, 30 et 31 décembre ni le 1er janvier (pause du 28 au 30/12 décidée par Lenny le 21/12). Les 28-30/12, BOS prépare quand même 20 agences vérifiées par jour pour la reprise du 5 janvier.

## Légal (B2B en France, CNIL — ce n'est pas un conseil d'avocat)
- Uniquement des adresses génériques professionnelles publiées par l'agence (contact@, agence@, transaction@…), jamais d'adresse personnelle.
- Message en rapport avec leur métier. Expéditeur identifié (nom + activité). Désinscription simple dans chaque mail (le PS).
- Toute demande de ne plus être contacté → l'agence est notée « ne plus contacter » dans Prospects.md, définitivement.

## Anti-spam
- Texte brut, sans pièce jointe ni pixel de suivi, AUCUN lien (voir le contrôle avant envoi, point 6).
- Objet et 1re phrase personnalisés avec le nom de l'agence.
- 1 seule relance à J+4, dans le même fil. Pas de 3e mail.
- Arrêt immédiat et alerte à Lenny si plus de 2 mails reviennent en erreur dans la journée ou si Gmail signale un blocage.

## Cibles
- D'abord la Gironde hors agences déjà contactées (Arcachon, Libourne, Mérignac, Pessac, Talence, Bègles, rive droite, Médoc…), puis les autres grandes villes de Nouvelle-Aquitaine. L'installation se fait à distance, donc la distance ne bloque pas.
- On vise les petites agences indépendantes. Ni les sièges de grands réseaux, ni les agences déjà automatisées.
- L'adresse est vérifiée sur le site de l'agence ou sur un annuaire officiel. Jamais inventée.

## Contrôle avant envoi (demandé par Lenny le 27/12 : « à chaque fois tu vérifies les mails, tu modifies le moindre détail qui pourrait fausser la vente »)
Aucun mail ne part (prospection, relance, réponse, mail préparé par le QG des agents) sans passer ces 10 points. Si un point échoue, BOS corrige avant d'envoyer. Si BOS ne peut pas corriger avec certitude, le mail ne part pas.
1. Destinataire : bonne agence, adresse générique publiée par l'agence, jamais contactée hors relance prévue, pas « ne plus contacter », pas un siège de réseau.
2. Nom de l'agence et ville exacts, avec les bons accords (« à l'Agence… », « au Cabinet… »). Aucun reste de modèle (NOM_AGENCE, [ ]).
3. 1re ligne = le problème de l'agence. Vouvoiement partout. Jamais « je », « j'ai », « me », « mon ».
4. Tout ce qui est dit sur l'agence a été vu sur son site. Sinon, on l'enlève. Regarder aussi si l'agence a déjà un chat ou une IA qui répond aux acheteurs (cas Prestant, 27/12) : si oui, adapter l'accroche ou choisir une autre agence. Site inaccessible = le noter, ne rien affirmer.
5. Tout ce qui est promis est vrai aujourd'hui. Interdit : « la réponse part depuis votre boîte mail » (pas garanti), le pack 990 €, tout chiffre non mesuré.
6. AUCUN LIEN. Le connecteur Gmail remplace chaque lien par une longue adresse google.com/url (testé le 27/12 : texte brut, HTML et sans https, 3 fois sur 3). On donne le téléphone ou on demande un « oui ».
7. Pas de prix. Une seule demande à la fin, facile à répondre.
8. 90 mots environ, texte brut, sans pièce jointe, sans faute.
9. Signature complète (nom, activité, téléphone) et PS de désinscription.
10. Date et heure : mardi à vendredi, hors pause, 20 mails par jour au maximum. Après l'envoi, relire le mail tel qu'il est parti (get_message) sur le 1er mail de chaque lot : si le texte est déformé, stopper le lot.

## Test A/B (textes réécrits le 27/12, sans « je » et sans lien)
Les 15 mails du 22/12 avaient l'ancien texte : ils ne comptent plus. Le test repart de zéro le 5/01.

### Version A (délai de réponse)

Objet : Vos demandes d'acheteurs - NOM_AGENCE

Bonjour,

Quand un acheteur écrit à NOM_AGENCE à 21h, combien de temps attend-il votre réponse ?

S'il a écrit à plusieurs agences, la première qui répond a souvent une longueur d'avance pour la visite.

Un assistant peut préparer votre réponse en moins d'une minute : remerciement, créneaux de visite, question sur le financement. Vous la recevez sur votre téléphone et vous validez d'un clic. Rien ne part sans votre accord.

Le test est gratuit pendant 2 semaines, sans engagement. Voulez-vous voir un exemple sur l'une de vos annonces ? Un simple « oui » suffit.

Bonne journée,
Lenny Achille
Automatisation IA pour agences immobilières - Bordeaux
06 49 28 69 43

PS : si ce n'est pas pour vous, répondez « non » et vous ne recevrez plus de message.

### Version B (courte)

Objet : Question rapide - NOM_AGENCE

Bonjour,

Quand un acheteur écrit à NOM_AGENCE un soir ou pendant une visite, qui lui répond ?

Avec un assistant, votre réponse est prête en moins d'une minute sur votre téléphone. Vous validez d'un clic, rien ne part sans vous.

Le test est gratuit pendant 2 semaines. Voulez-vous voir un exemple sur l'une de vos annonces ? Répondez simplement « oui ».

Bonne journée,
Lenny Achille
Automatisation IA pour agences immobilières - Bordeaux
06 49 28 69 43

PS : si ce n'est pas pour vous, répondez « non » et vous ne recevrez plus de message.

### Relance J+4 (A et B, dans le même fil)

Bonjour,

Un acheteur vous a-t-il écrit ces derniers jours sans recevoir de réponse le soir même ?

C'est pour ces messages-là que l'assistant existe : votre réponse est prête en moins d'une minute, vous validez d'un clic, rien ne part sans vous.

Voulez-vous voir la réponse qu'il préparerait pour l'une de vos annonces ? Un simple « oui » suffit.

Bonne journée,
Lenny Achille
06 49 28 69 43

PS : si ce n'est pas pour vous, répondez « non » et vous ne recevrez plus de message.

(Pour les relances du 5/01 uniquement, remplacer « ces derniers jours » par « pendant les fêtes ».)

## Règle d'arrêt du test A/B (validée par Lenny le 21/12)
- On compare seulement quand chaque version a 40 premiers envois avec le NOUVEAU texte (sans compter les relances) ET que les derniers ont au moins 3 jours ouvrés. Reprise le 5/01, donc comparaison mi-janvier au plus tôt.
- « Réponse » = toute réponse écrite d'une agence (intéressée, question ou refus). Les réponses automatiques et les erreurs ne comptent pas.
- Une version a au moins 2 réponses de plus que l'autre → on la garde et on teste une nouvelle version contre elle (la C « vendeur » en premier).
- Écart de 0 ou 1 → égalité : on garde les deux et on refait 40 envois chacune.
- Les deux à 0 → on change d'angle (version C vendeur), pas de volume.
- Petits volumes : c'est indicatif, pas une preuve statistique. BOS tient le compte dans Core/Prospects.md.

## Version C « vendeur » (réécrite le 27/12, PAS encore utilisée)
À utiliser seulement selon la règle d'arrêt ci-dessus ou sur accord de Lenny.

Objet : Une estimation demandée un dimanche - NOM_AGENCE

Bonjour,

Quand un propriétaire écrit à NOM_AGENCE un dimanche pour faire estimer sa maison, qui lui répond avant lundi ?

S'il a contacté plusieurs agences, celle qui répond la première a souvent un temps d'avance pour le rendez-vous.

Un assistant peut préparer votre réponse en moins d'une minute : il remercie le propriétaire et lui propose un rendez-vous d'estimation. Il ne donne jamais de prix, l'estimation reste votre métier. Vous validez d'un clic depuis votre téléphone, rien ne part sans vous.

Le test est gratuit pendant 2 semaines. Voulez-vous voir un exemple ? Un simple « oui » suffit.

Bonne journée,
Lenny Achille
Automatisation IA pour agences immobilières - Bordeaux
06 49 28 69 43

PS : si ce n'est pas pour vous, répondez « non » et vous ne recevrez plus de message.

### Relance J+4 de la version C (dans le même fil)

Bonjour,

Si un propriétaire vous écrit ce week-end pour une estimation, voulez-vous voir la réponse que l'assistant préparerait pour vous ? Un simple « oui » suffit, sans engagement.

Bonne journée,
Lenny Achille
06 49 28 69 43

PS : si ce n'est pas pour vous, répondez « non » et vous ne recevrez plus de message.
