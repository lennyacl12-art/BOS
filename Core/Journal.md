# Journal

## 2026-12-18 — Onboarding
- Onboarding complété (infos partielles : localisation, budget, niveau IA, objectif à préciser)
- Niveau : Pré-lancement
- Projet : agence IA pour pharmacies (idée de sa mère, qui y travaille)
- A refusé un pivot vers la boucherie → respecté, règle ajoutée dans CLAUDE.md
- Bottleneck identifié : problème non validé auprès d'un titulaire
- Premières actions : interview mère (script BOS) → RDV titulaire
- Lenny s'engage à interviewer sa mère ce soir (6 questions courtes)
- Infos : Bordeaux, budget 0 €. BOS a rédigé la phrase pour la mère + le message au titulaire (demande d'échange de 20 min, pas de vente).

## 2026-12-18 (soir) — Révélation IA Immo
- Lenny a déjà une agence IA immo depuis ~1 semaine : réponse auto aux leads acheteurs (Make + Gemini + Telegram), 290 €/mois, 2 sem. de test gratuit, 3 places.
- Résultat : 0 réponse aux emails froids, 0 vue Insta, 0 client.
- Vidéo explicative analysée : offre claire, le problème est la distribution, pas l'offre.
- Décision BOS recommandée : focus immo (trafic direct), pharmacie = 1 seule conversation de validation.

## 2026-12-28 — Site AF Terrassement (père)
- Pas de nouvelles depuis le 18/12 sur : réponses de la mère, titulaire pharmacie, prospection immo → à demander.
- Lenny demande un site pour l'entreprise de son père : AF Terrassement, Saint-Laurent-du-Bois (33).
- BOS a construit la v1 (Output/af-terrassement/index.html) : hero avec accroche, animations au scroll, header compact, compteurs, boutons magnétiques (souris), reduced-motion, mobile.
- Aucune trace en ligne d'AF Terrassement (ni avis Google, ni annuaire trouvé) → avis, chiffres, téléphone, e-mail, SIRET à fournir. Rien d'inventé : bandeau « aperçu » + tags « exemple » sur les chiffres.
- Lien possible : le cold email terrassement/piscine (qualification de devis) → le père peut être le 1er cas client.
- 28/12 : ajout formulaire de prise de RDV (FormSubmit → e-mail du père, à activer au 1er envoi). Champs qualif (début travaux, permis) = démo de l'offre qualification de devis.
- Site : avis réels (22 affichés / 23), 8 photos, coordonnées, 16 ans / 3 000+ chantiers, SIRET, hero repositionné « piscine posée au centimètre près ».
- 28/12 : aperçu du site créé sur claude.ai (privé, Lenny le partage) : https://claude.ai/artifact/DYtJea2KWsYWom8UG1Tw3h — formulaire non fonctionnel dans cet aperçu (envois externes bloqués) ; vraie mise en ligne (Netlify) en attente de l'adresse postale.
- 28/12 : chiffres avis corrigés d'après la fiche Google (4,9/5, 43 avis Google + 3 PagesJaunes 5/5), adresse 49 lieu-dit Planton 33540, mentions légales, données structurées LocalBusiness. Mise en ligne Netlify : Lenny a dit « pas maintenant ».
- 28/12 : zone = rayon 50 km autour du domicile (Entre-deux-Mers, Sud-Gironde, Libournais, Marmandais). Aperçu claude.ai mis à jour pour envoi au père par mail.
- 28/12 : SITE EN LIGNE https://af-terrassement.netlify.app (Netlify, projet af-terrassement, accès public). Bandeau brouillon retiré, hébergeur ajouté aux mentions légales. À faire par le père : ajouter l'URL dans sa fiche Google Business Profile ; cliquer le lien d'activation FormSubmit au 1er envoi du formulaire.
- 28/12 : domaine af-terrassement.com acheté sur Netlify (14,82 $ 1re année, renouvellement auto 18,03 $/an, carte Visa ••6792 du compte Netlify de Lenny). Site redéployé avec URL canonique + robots.txt + sitemap.xml. À faire : fiche Google du père → Site Web = https://af-terrassement.com ; activation FormSubmit ; Search Console.
- 28/12 : fiche Google du père → Site Web = https://af-terrassement.com/ enregistré (en attente d'examen Google). Reste : test formulaire + activation FormSubmit.
- 28/12 : QG des agents pour AF Terrassement créé (Output/qg-af-terrassement/index.html) : repère les constructeurs de maisons (NAF 41.20A) à 50 km via l'API publique Recherche d'entreprises, enquête sites/e-mails via Gemini + recherche Google, score /100, mails prêts à valider dans Gmail. Testé uniquement avec données simulées (APIs bloquées dans mon environnement).
- 28/12 : QG mis en ligne sur https://qg-af-terrassement.netlify.app (accès protégé : connexion Netlify de l'équipe requise ; robots.txt Disallow).
- 28/12 : QG testé en réel par Lenny : 200 constructeurs repérés (= plafond 8 pages × 25 du code), 35 clients potentiels (score ≥ 50). Enquête Gemini pas encore lancée.
- 28/12 : enquête Gemini bloquée — quota dépassé sur clé gratuite (recherche Google via Gemini probablement non incluse au gratuit ; à confirmer). Passage en mode manuel : bouton « Chercher sur Google » + « Préparer le mail sans lire le site ». Option payante (billing AI Studio) laissée au choix de Lenny.
- 28/12 : info clé — le père a une secrétaire chargée de trouver des clients. Le QG = outil d'aide à la prospection pour elle (liste classée), c'est elle qui fait la démarche.
- 28/12 : QG transformé en appli installable (PWA : manifest, icône AF, service worker, bouton « Installer l'appli ») pour la secrétaire. Accès ouvert sans login (lien non référencé : noindex + robots Disallow). Chaque appareil garde ses propres données.
- 28/12 (soir) : Lenny veut une assistante vocale « comme Alia » pour son père (AF Terrassement). Pas encore construite. Décision en attente : qui l'utilise (père / secrétaire / Lenny) — pour lire la boîte af.terrassement@gmail.com il faut un compte Claude connecté à CETTE boîte Gmail. Contenu proposé : demandes de devis (mails + formulaire site), prospection constructeurs, avis Google, météo chantiers 7 j. Lenny a fermé pour la soirée.
