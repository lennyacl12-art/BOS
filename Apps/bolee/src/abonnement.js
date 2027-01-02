// Point unique de branchement du paiement.
// Aujourd'hui : simulation, AUCUN débit. À remplacer par les achats intégrés
// Apple / Google (par exemple via RevenueCat) dans un « development build ».
// Les prix sont des hypothèses à tester ; en production, afficher ceux du store.
export const MODE_TEST = true;
export const OFFRES = [
  { id: 'an', nom: 'Un an', prix: '29,99 €', detail: 'soit 2,50 € par mois' },
  { id: 'mois', nom: 'Un mois', prix: '4,99 €', detail: 'sans engagement' },
];
export async function acheter(id) { return { actif: true, offre: id, test: true }; }
export async function restaurer(abo) { return abo ?? null; }
