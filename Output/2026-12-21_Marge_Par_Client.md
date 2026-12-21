# Coût et marge par client (calcul du 21/12/2026)

⚠️ Ajout 21/12 19h : ce calcul suppose une micro-entreprise. Or un mineur non émancipé ne peut pas être micro-entrepreneur (service-public F31627 + guides 2026). Lignes URSSAF à refaire selon le statut choisi (voir Core/Idees.md, 21/12 n°1).

Hypothèses à vérifier, rien d'inventé : chaque chiffre a sa source ou est marqué « estimation ».

## Coûts par client et par mois
| Poste | Montant retenu | Source / confiance |
|---|---|---|
| Make (formule Core, 10 000 crédits/mois) | 16 € (pessimiste) | Sources tierces 2026 : entre 9 et 16 $/mois selon la facturation (Latenode sept. 2026, Zapier mai 2026, Emergent juil. 2026, G2). make.com non consultable d'ici : à vérifier avant d'acheter. Confiance moyenne. |
| Gemini (formule payante) | 5 € (large) | Estimation : ~1 500 tokens lus + ~400 écrits par demande. Prix pessimiste 1,5 $ / 7,5 $ par million de tokens (tarif Flash annoncé à partir du 1/01/2027 sur Vertex AI). Donne environ 0,005 $ par demande, soit ~3 $ pour 600 demandes. Confiance moyenne sur l'ordre de grandeur. |
| Telegram, Gmail | 0 € | Gratuits. |
| URSSAF micro-entreprise | 25,8 % du prix | Taux BNC 2026 de 25,6 % + formation 0,2 % (taux le plus haut possible ; si l'activité est classée BIC services : 21,2 %). À confirmer à l'ouverture. Confiance bonne. |
| Partenaire (s'il a apporté le client) | 20 % de l'abonnement, 12 mois | Accord du 18/12. Rien sur l'installation. |

Crédits Make consommés (mesuré sur les 2 scénarios actuels) : environ 5 crédits par demande reçue + 4 à 6 quand l'agent clique (Envoyer, Ignorer), + 7 de plus s'il demande une modification. Donc ~11 à 18 crédits par demande. Une formule Core (10 000 crédits) couvre environ 550 à 900 demandes par mois, à partager entre tous les clients. Le volume de demandes d'une agence est inconnu : on le mesurera pendant le premier test.

## Ce qui te reste par mois (après URSSAF et outils)
| Formule | Client trouvé par toi | Client apporté par le partenaire (12 premiers mois) |
|---|---|---|
| Pionnier 290 € | ≈ 194 € | ≈ 136 € |
| Standard 590 € | ≈ 417 € | ≈ 299 € |
| Installation standard 490 € (une fois) | ≈ 364 € | ≈ 364 € (pas de commission) |

Calcul : prix − 25,8 % URSSAF − 21 € d'outils − 20 % partenaire s'il y a lieu. En micro-entreprise, l'URSSAF se calcule sur le prix encaissé, même si une partie part au partenaire.

## Temps (estimation)
- Installation : ~1 h (15 min d'appel + réglages). Suivi : ~1 h/mois au début.
- Avec 290 € et ~2 h le premier mois, ça reste rentable. Le vrai risque, c'est un client qui demande beaucoup d'ajustements : c'est pour ça que le scénario unique multi-agences (idée du 18/12) devient utile dès 3 clients.

## Ce que ça veut dire
- Les outils sont très peu chers (~21 € pessimiste). La marge dépend surtout de l'URSSAF, du partenaire et de ton temps.
- Le tarif pionnier reste rentable même via le partenaire (~136 €/mois).
- Objectif 30 000 €/mois de chiffre d'affaires = environ 51 agences au tarif standard. Au-delà de ~83 600 €/an de chiffre d'affaires, la micro-entreprise ne suffit plus (plafond prestations de services 2026) : il faudra changer de statut bien avant l'objectif.
- Avant la 1re vraie installation (accord de Lenny nécessaire) : passer Make en Core et Gemini en payant ≈ 21 €/mois max au total.
