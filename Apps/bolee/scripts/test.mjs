import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const charger = (f) => import('data:text/javascript;base64,' + Buffer.from(readFileSync(new URL('../src/' + f, import.meta.url))).toString('base64'));
const c = await charger('calcul.js'), { ALIMENTS } = await charger('aliments.js');
const p = { prenom: 'A', email: 'a@b.fr', age: '34', taille: '168', poids: '66,0', sexe: 'f', activite: 1.375, but: 'garder' };
assert.equal(c.repos(p), 1379); assert.equal(c.objectif(p), 1900); assert.equal(c.verifier(p), null);
assert.equal(c.objectif({ ...p, activite: 1.2, but: 'perdre' }), 1410); // jamais bien sous, ni sous, le repos (1379)
for (const activite of [1.2, 1.375, 1.55, 1.725]) for (const poids of ['50', '66', '120']) { const q = { ...p, poids, activite, but: 'perdre' }; assert.ok(c.objectif(q) >= c.repos(q) - 5); }
assert.match(c.verifier({ ...p, age: '16' }), /adultes/);
assert.match(c.verifier({ ...p, poids: '50', but: 'perdre' }), /déjà bas/);
assert.match(c.verifier({ ...p, email: 'x' }), /e-mail/);
assert.equal(c.cle(new Date(2027, 0, 1, 0, 5)), '2027-01-01');
assert.equal(c.cle(c.ilYa(1, new Date(2027, 0, 1))), '2026-12-31');
assert.equal(c.simple('Œuf Pâtes'), 'oeuf pates');
assert.equal(new Set(ALIMENTS.map((a) => a.nom)).size, ALIMENTS.length);
for (const a of ALIMENTS) { // cohérence kcal / macronutriments, hors alcool et fibres
  assert.ok([a.g, a.kcal, a.p, a.gl, a.l].every(Number.isFinite), a.nom);
  if (/Vin|Bière/.test(a.nom)) continue;
  const k = 4 * a.p + 4 * a.gl + 9 * a.l; assert.ok(Math.abs(k - a.kcal) <= Math.max(8, a.kcal * 0.12), `${a.nom} ${a.kcal} / ${k}`);
}
console.log('OK', ALIMENTS.length, 'aliments');
