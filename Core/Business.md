# Business

## Stade (MAJ 16/12/2026)
PMF, pré-revenue. Service : automatisation IA pour agences immobilières de Bordeaux métropole. 31 agences contactées par mail (14-15/12), 0 réponse au 16/12, relances 18-19/12. Aucun client, aucun test en cours.

## Offre agence immo (validée 15/12)
- Produit : assistant IA qui rédige en < 1 min une réponse personnalisée à chaque demande d'acheteur, validée par l'agence avant envoi.
- Test : 2 semaines gratuites, installation offerte.
- Tarif pionnier (3 premières agences) : 290 €/mois, sans engagement, bloqué 1 an. Installation offerte. Contrepartie (validée par Lenny le 21/12) : étude de cas avec les VRAIS résultats de l'agence (demandes traitées, délai de réponse), publiée seulement après accord écrit sur le texte, nom anonyme possible. Aucun chiffre inventé.
- Tarif standard : 490 € d'installation + 590 €/mois.
- Pack complet 990 €/mois : affiché sur le site depuis le 17/12 en PRÉVENTE « Lancement en janvier, réservez votre place » (ancrage prix, affiché en premier) (relances, qualification, créneaux de visite). PAS encore construit — à construire seulement si une agence le demande.
- Site : https://reponse-acheteurs.netlify.app (Netlify gratuit, compte de Lenny). Ancien lien encore actif, à ne plus donner : https://claude.ai/artifact/7hEtvSKvPWqFsvJEqW7fZx. Antisèche appels : https://claude.ai/artifact/T7KP6FWdxfWY36UjYusK3Y

## Système (opérationnel, testé de bout en bout le 16/12)
- Chaîne : mail acheteur/vendeur → Make (mailhook) → Gemini rédige → Telegram (✅ Envoyer / ✏️ Modifier / 🗑 Ignorer) → envoi via Gmail.
- Make plan gratuit : 2 scénarios actifs max, ~1 000 opérations/mois. Une installation = 2 scénarios → le plan gratuit tient la démo OU 1 client. Plan payant à prévoir dès le 1er test réel (prix à vérifier sur make.com).
- Gemini : palier gratuit aujourd'hui → palier payant avant une vraie installation (données clients).
- Démo publique : site + vidéo 29 s (v5). Contenu fictif : « Agence Démo Bordeaux » / Julie Martin.

## Finances
- Coût et marge par client calculés le 21/12 (Output/2026-12-21_Marge_Par_Client.md) : outils ≈ 21 €/mois max par client (Make Core + Gemini payant), URSSAF ≈ 25,8 %. Reste ≈ 194 € (290 €) / 417 € (590 €) par mois ; via le partenaire ≈ 136 € / 299 €. Plafond micro 83 600 €/an à anticiper.
Capital ~5 € + 30 €/mois d'épargne. Coûts actuels : 0 €. Micro-entreprise pas encore ouverte (nécessaire avant le 1er paiement).

## Archivé — piste e-commerce « Grain Debout » (14/12, en pause)
### Stade
Pré-lancement. Projet : marque e-commerce premium (Shopify), marché FR/UE, prix 70-150 €, acquisition TikTok/Insta/Meta, sans visage.

### Pistes produit (Phase 1 — 14/12/2026)
Shortlist : planche bois de bout gravée + huile d'entretien (piste #1), baume au suif de bœuf (extension, conformité cosmétique), kit d'affûtage. Angle : crédibilité boucher. Voir Output/2026-12-14_Phase1_Etude_Marche.md.

### Finances
Capital ~5 €. Tests pub estimés 300-1000 € → gap de capital.

### Produit retenu (14/12/2026)
Marque « Grain Debout » (nom à vérifier INPI/EUIPO/domaine). Planche noyer bois de bout : Essentielle 89 €, Signature 119 €, Grande 149 €, kit entretien 19 € (récurrence), gravure +15 €.
Coût rendu estimé ~45 € (Signature, dropship Chine). Marge contributive ~54 € sans pub / franchise TVA.
Canal : TikTok faceless (mains, boucherie). Pub seulement après premières ventes.
Business plan : Output/2026-12-14_Grain_Debout_Business_Plan.pdf

## Équipe (17/12/2026)
- Un ami de Lenny va démarcher les agences (appels). Rémunération proposée 18/12 : apporteur d'affaires (pas associé), 20 % des abonnements effectivement payés pendant 12 mois, rien sur test/installation, payé seulement une fois les statuts en place. Accord : Output/2026-12-18_Accord_Apporteur_Affaires.pdf (à signer). Guide partenaire : https://claude.ai/artifact/RQUbQQvx1ndsuxgtC3ZKCz
