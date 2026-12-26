# {affiché|prononcé} ; M = Maya, L = Léo
S=[
("intro","",[
"L:Maya, j'ai vu une vidéo : un mec gagne {1 000 €|mille euros} par jour en faisant du trading. Je commence quand ?",
"M:Salut Léo ! Doucement. Le trading, ça existe, mais la plupart des débutants y perdent de l'argent.",
"M:Donne-moi quelques minutes, et tu comprendras comment ça marche, pour de vrai."]),
("sneaker","C'est quoi, trader ?",[
"M:Imagine une paire de baskets en édition limitée. Tu l'achètes {100 €|cent euros}.",
"M:Une semaine plus tard, tout le monde la veut. Tu la revends {130 €|cent trente euros}. Tu as gagné {30 €|trente euros}.",
"L:Et si plus personne n'en veut ?",
"M:Alors tu la revends {70 €|soixante-dix euros}, et tu as perdu {30 €|trente euros}.",
"M:Trader, c'est ça : acheter et revendre, en essayant de profiter des variations de prix."]),
("assets","Qu'est-ce qu'on achète ?",[
"M:Au lieu de baskets, les {traders|tradeurs} achètent des actifs financiers. En voici quatre grandes familles.",
"M:Les actions : un petit morceau d'une entreprise. Si l'entreprise prend de la valeur, ton morceau aussi.",
"M:Les devises : l'euro, le dollar, le yen. Ce marché s'appelle le forex.",
"M:Les matières premières : l'or, le pétrole, le blé.",
"M:Et les cryptomonnaies, comme le bitcoin. Leur prix peut bouger très vite, et très fort.",
"L:Et on achète ça où ?",
"M:Sur un marché, comme la Bourse. Tu passes par un intermédiaire : le courtier. C'est souvent une simple application."]),
("tug","Pourquoi le prix bouge ?",[
"M:Le prix, c'est un tir à la corde entre les acheteurs et les vendeurs.",
"M:Les acheteurs sont plus pressés ? Le prix monte.",
"M:Les vendeurs sont plus pressés ? Le prix descend.",
"L:Et qu'est-ce qui les fait changer d'avis ?",
"M:Les nouvelles : de bons résultats, une crise, une décision de banque centrale. Et les émotions : la peur et l'envie.",
"M:Retiens bien ça : personne ne peut prédire le prix à coup sûr. Personne."]),
("candles","Lire un graphique",[
"M:Voici un graphique. De gauche à droite, le temps passe. De bas en haut, le prix monte.",
"M:Chaque bougie résume une période, par exemple une journée.",
"M:Le corps va du prix d'ouverture au prix de fermeture. Les mèches montrent le plus haut et le plus bas.",
"M:Verte : le prix a fini plus haut qu'au départ. Rouge : il a fini plus bas.",
"L:Donc si je vois plein de bougies vertes, ça va continuer à monter ?",
"M:Pas forcément ! Quand le prix va surtout dans un sens, on parle de tendance. Elle peut s'arrêter à tout moment."]),
("orders","Passer un ordre",[
"M:Pour acheter ou vendre, tu envoies un ordre. Il y en a trois à connaître.",
"M:L'ordre au marché : j'achète tout de suite, au prix disponible.",
"M:L'ordre limite : j'achète seulement si le prix descend jusqu'au niveau que j'ai choisi.",
"M:Et le {stop-loss|stoppe losse} : si le prix tombe trop bas, on vend automatiquement, pour limiter la perte.",
"L:Comme une ceinture de sécurité !",
"M:Oui. Mais elle n'évite pas tous les dégâts : si le prix chute d'un coup, tu peux vendre plus bas que prévu."]),
("fees","Les frais, ce petit trou",[
"M:Chaque opération a un coût : la commission, et le {spread|sprède}, l'écart entre le prix d'achat et le prix de vente.",
"L:Un euro par-ci, un euro par-là, ça change rien, non ?",
"M:Cinquante allers-retours à {1 €|un euro}, ça fait {50 €|cinquante euros}. Si tu avais {100 €|cent euros}, la moitié est partie en frais."]),
("short","Parier sur la baisse",[
"M:On peut aussi gagner quand le prix baisse. Ça s'appelle la vente à découvert.",
"M:Tu empruntes une action et tu la vends {100 €|cent euros}. Le prix baisse, tu la rachètes {80 €|quatre-vingts euros}. Tu la rends, et tu gardes {20 €|vingt euros}.",
"L:Et si le prix monte ?",
"M:Là, tu perds. Et comme un prix peut monter sans limite, ta perte peut devenir énorme."]),
("lever","L'effet de levier",[
"M:Le levier, c'est trader avec plus d'argent que tu n'en as. Avec {100 €|cent euros} et un levier de dix, tu joues comme si tu avais {1 000 €|mille euros}.",
"M:Le prix monte de {10 %|dix pour cent} ? Tu doubles ta mise.",
"M:Il baisse de {10 %|dix pour cent} ? Tu as tout perdu.",
"L:En fait, c'est une loupe : ça grossit les gains, mais aussi les pertes.",
"M:Exactement. Et c'est l'un des plus gros pièges pour un débutant."]),
("risk","Protéger son argent",[
"M:La compétence la plus importante, ce n'est pas deviner. C'est survivre.",
"M:Si tu perds {50 %|cinquante pour cent}, il te faut gagner {100 %|cent pour cent} pour revenir au départ.",
"M:Alors beaucoup de {traders|tradeurs} prudents risquent environ {1 %|un pour cent} de leur capital par opération.",
"M:Dix pertes de suite en risquant {1 %|un pour cent} : il te reste environ {90 €|quatre-vingt-dix euros} sur {100|cent}. En risquant {10 %|dix pour cent} : {35 €|trente-cinq euros}."]),
("expect","Avoir raison à chaque fois ?",[
"L:Il faut avoir raison à chaque fois pour gagner ?",
"M:Non. Imagine dix opérations. Six perdantes, à moins {10 €|dix euros}. Et quatre gagnantes, à plus {20 €|vingt euros}.",
"M:Moins soixante, plus quatre-vingts : tu gagnes {20 €|vingt euros}, avant les frais.",
"M:Le plus dur, c'est de trouver une méthode qui garde cet avantage longtemps. La plupart des gens n'y arrivent pas."]),
("mind","Ton pire ennemi : toi",[
"M:Le piège suivant est dans ta tête.",
"M:La peur de rater : tu achètes parce que tout le monde en parle, souvent trop tard.",
"M:La vengeance : tu perds, tu t'énerves, et tu mises plus gros pour te refaire.",
"M:L'excès de confiance : trois opérations gagnantes, et tu te crois invincible.",
"L:Aïe. Je me reconnais un peu.",
"M:L'antidote, c'est un plan écrit avant d'acheter. Pourquoi j'entre. Où je sors si j'ai tort. Où je sors si j'ai raison."]),
("stats","Les vrais chiffres",[
"M:Le régulateur européen a regardé les {CFD|cé èf dé}, des produits à effet de levier. Entre {74|soixante-quatorze} et {89 %|quatre-vingt-neuf pour cent} des comptes de particuliers y perdent de l'argent.",
"L:Ah ouais, quand même. Et investir, c'est pareil ?",
"M:Non. Le {trader|tradeur} vise des gains en quelques minutes, jours ou semaines. L'investisseur garde pendant des années, souvent un panier de centaines d'entreprises.",
"M:Investir comporte aussi un risque de perte. Mais ça demande moins de temps, et en général moins de frais."]),
("scam","Les arnaques",[
"M:Autre danger : les arnaques. Voici les signaux d'alerte.",
"M:Des gains garantis. Une pression pour payer vite. Des captures d'écran et des voitures de luxe.",
"M:Et le pire : on te demande de payer encore, pour débloquer tes gains.",
"M:Avant de verser un euro, vérifie sur le site de l'{AMF|a èm èf}, le gendarme de la Bourse en France. Il publie des listes noires. Mais un site absent de la liste n'est pas forcément sûr."]),
("start","Par où commencer ?",[
"L:OK. Et moi, à quinze ans, je fais quoi ?",
"M:Pour ouvrir seul un compte de trading, il faut en général être majeur. Mais tu peux déjà t'entraîner avec de l'argent fictif.",
"M:Choisis un seul marché, note chaque opération dans un journal, et regarde tes résultats après plusieurs mois.",
"L:Et un robot de trading ?",
"M:Un robot suit des règles, sans émotion. Mais si les règles sont mauvaises, il perd, sans se poser de questions. Alors on le teste d'abord, frais compris."]),
("recap","Les 5 règles à retenir",[
"M:On résume, en cinq règles.",
"M:Un : trader, c'est acheter et revendre pour profiter des variations de prix.",
"M:Deux : personne ne connaît l'avenir.",
"M:Trois : risque peu, et prévois ta sortie.",
"M:Quatre : méfie-toi du levier et des promesses.",
"M:Cinq : commence en fictif, et ne joue jamais l'argent dont tu as besoin.",
"L:Et le mec aux {1 000 €|mille euros} par jour, alors ?",
"M:Demande-lui ses résultats complets, pertes comprises. Tu verras bien s'il répond !"]),
]
