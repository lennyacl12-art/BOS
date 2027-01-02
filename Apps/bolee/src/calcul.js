// Calculs purs, sans interface : testés par scripts/test.mjs
export const REPAS = [
  { id: 'matin', nom: 'Petit-déj', couleur: '#FFC93C' },
  { id: 'midi', nom: 'Déjeuner', couleur: '#C2185B' },
  { id: 'soir', nom: 'Dîner', couleur: '#2E9E5B' },
  { id: 'encas', nom: 'Encas', couleur: '#FF8A4C' },
];
export const ACTIVITES = [
  { id: 1.2, nom: 'Plutôt assis' },
  { id: 1.375, nom: 'Je marche un peu' },
  { id: 1.55, nom: 'Sport 3 fois par semaine' },
  { id: 1.725, nom: 'Très actif' },
];
export const BUTS = [
  { id: 'perdre', nom: 'Perdre doucement' },
  { id: 'garder', nom: 'Garder mon poids' },
  { id: 'prendre', nom: 'Prendre du poids' },
];
export const nombre = (t) => Number(String(t ?? '').trim().replace(',', '.'));
export const imc = (p) => nombre(p.poids) / (nombre(p.taille) / 100) ** 2;

// Renvoie un message d'erreur, ou null si le profil est exploitable.
export function verifier(p) {
  if (!p.prenom?.trim()) return 'Indique ton prénom.';
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(p.email?.trim() || '')) return 'Vérifie ton adresse e-mail.';
  const age = nombre(p.age), taille = nombre(p.taille), poids = nombre(p.poids);
  if (!(age >= 1 && age <= 110)) return 'Indique ton âge.';
  if (age < 18) return 'Bolée est réservée aux adultes. Pour un mineur, parles-en à un médecin.';
  if (!(taille >= 120 && taille <= 230)) return 'Indique ta taille en centimètres.';
  if (!(poids >= 30 && poids <= 300)) return 'Indique ton poids en kilos.';
  if (p.but === 'perdre' && imc(p) < 20) return 'Ton poids est déjà bas pour ta taille : choisis un autre objectif, ou vois avec un médecin.';
  return null;
}
// Métabolisme de repos : équation de Mifflin-St Jeor (1990).
export const repos = (p) => 10 * nombre(p.poids) + 6.25 * nombre(p.taille) - 5 * nombre(p.age) + (p.sexe === 'h' ? 5 : -161);
// Écart limité à 15 % et jamais sous le métabolisme de repos.
export function objectif(p) {
  const base = repos(p), depense = base * p.activite;
  const k = p.but === 'perdre' ? 0.85 : p.but === 'prendre' ? 1.1 : 1;
  return Math.round(Math.max(base, depense * k) / 10) * 10;
}
export function apport(aliment, portions) {
  const q = (aliment.g * portions) / 100;
  return { kcal: Math.round(aliment.kcal * q), p: aliment.p * q, l: aliment.l * q, gl: aliment.gl * q };
}
export const total = (lignes = []) =>
  lignes.reduce((t, x) => ({ kcal: t.kcal + x.kcal, p: t.p + x.p, gl: t.gl + x.gl, l: t.l + x.l }), { kcal: 0, p: 0, gl: 0, l: 0 });
// Date locale, pas UTC.
export const cle = (d = new Date()) =>
  `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
export const ilYa = (n, d = new Date()) => new Date(d.getFullYear(), d.getMonth(), d.getDate() - n, 12);
export const simple = (t) => t.toLowerCase().replace(/œ/g, 'oe').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
