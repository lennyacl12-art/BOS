// Valeurs APPROXIMATIVES pour 100 g, saisies pour le prototype.
// AVANT PUBLICATION : les remplacer par la table Ciqual de l'Anses.
// [nom, mesure, grammes par mesure, kcal, protéines, glucides, lipides]
const T = `Baguette|morceau long comme la main|60|275|9|56|1.5
Pain complet|tranche|40|245|9|44|2.5
Croissant|pièce|50|410|8|45|22
Flocons d'avoine|poignée|30|370|13|60|7
Beurre|noix|10|745|0.7|0.6|82
Confiture|cuillère|15|250|0.4|61|0.2
Yaourt nature|pot|125|60|4|5|2.7
Fromage blanc|petit bol|150|75|7.5|4|3.2
Lait demi-écrémé|verre|200|46|3.3|4.8|1.5
Œuf|pièce|55|145|12.5|0.7|10.3
Pomme|pièce|150|54|0.3|12|0.2
Banane|pièce|120|90|1.1|20|0.3
Orange|pièce|150|47|0.9|9|0.2
Raisin|poignée|80|70|0.7|16|0.2
Amandes|petite poignée|25|610|21|9|52
Riz cuit|poing|150|135|2.8|29|0.4
Pâtes cuites|poing|150|145|5|28|0.9
Semoule cuite|poing|150|135|4.5|27|0.5
Pommes de terre|poing|150|80|1.9|17|0.1
Frites|poing|120|290|3.5|36|14
Lentilles cuites|poing|150|115|9|17|0.5
Pois chiches|poing|130|140|8|20|2.5
Poulet rôti|paume|120|170|28|0|6.5
Steak haché 5 %|paume|110|130|21|0|5
Saumon|paume|120|200|20|0|13
Cabillaud|paume|130|80|18|0|0.7
Thon en boîte|petite boîte|95|115|26|0|1
Jambon blanc|tranche|45|115|20|1|3.5
Saucisse|pièce|100|290|15|1.5|25
Tofu|paume|100|140|14|2|8.5
Haricots verts|deux mains|150|30|2|4|0.2
Carottes|deux mains|120|38|0.8|7|0.3
Tomates|deux mains|150|19|0.8|3|0.3
Salade verte|deux mains|60|15|1.3|1.5|0.2
Courgettes|deux mains|150|18|1.2|2|0.3
Ratatouille|poing|180|65|1.2|5|4
Soupe de légumes|bol|250|38|0.9|5.5|1.2
Avocat|demi|80|170|1.8|2|17
Camembert|part|30|270|20|0.5|21
Comté|deux doigts|30|415|27|0.5|34
Huile d'olive|cuillère|10|900|0|0|100
Vinaigrette|cuillère|12|450|0.5|3|48
Quiche lorraine|part|150|290|10|20|19
Pizza margherita|demi|180|240|10|31|8
Croque-monsieur|pièce|150|260|13|21|13.5
Galette complète|pièce|250|185|10|16|9
Couscous au poulet|assiette|400|130|8|15|4
Bœuf bourguignon|assiette|300|120|13|4|5
Chocolat noir|deux carrés|20|560|8|38|41
Crêpe au sucre|pièce|70|240|6|34|8.5
Glace vanille|boule|55|205|3.5|24|10.5
Café sans sucre|tasse|100|2|0.1|0.3|0
Jus d'orange|verre|200|44|0.7|9.5|0.1
Soda|verre|200|42|0|10.5|0
Vin rouge|verre|125|83|0.1|0.3|0
Bière|demi|250|42|0.4|3|0`;
export const ALIMENTS = T.split('\n').map((l) => {
  const [nom, mesure, ...n] = l.split('|');
  const [g, kcal, p, gl, li] = n.map(Number);
  return { nom, mesure, g, kcal, p, gl, l: li };
});
