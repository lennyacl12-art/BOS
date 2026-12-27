/* Voix d'Alia : modèle Supertonic 3 (Supertone, licence OpenRAIL-M), calculé sur le PC, rien n'est envoyé. */
importScripts('ort.wasm.min.js');
ort.env.wasm.wasmPaths = new URL('.', self.location.href).href;
ort.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, Math.max(1, (navigator.hardwareConcurrency || 2) - 1)) : 1;
const SR = 44100, BLOC = 512 * 6, DIM = 24 * 6, FICHIERS = { dp: 1, te: 2, ve: 3, vo: 1 };
let S = {}, IDX, TTL, DP, pret;
const lis = async (u) => { const r = await fetch(u); if (!r.ok) throw new Error(u + ' ' + r.status); return new Uint8Array(await r.arrayBuffer()); };
const charge = async () => {
  const total = 8; let n = 0; const suivi = (x) => { postMessage({ type: 'charge', part: ++n / (total + 1) }); return x; };
  const [idx, sty, ...m] = await Promise.all([lis('idx.bin'), lis('styles.bin'), ...Object.entries(FICHIERS).map(async ([k, c]) => {
    const p = await Promise.all(Array.from({ length: c }, (_, i) => lis(`${k}${i}.bin`).then(suivi))), b = new Uint8Array(p.reduce((a, x) => a + x.length, 0)); let o = 0; for (const x of p) { b.set(x, o); o += x.length; } return [k, b];
  })]);
  IDX = new Int32Array(idx.buffer); const f = new Float32Array(sty.buffer, 48); TTL = (v) => f.slice(v * 12800, (v + 1) * 12800); DP = (v) => f.slice(128000 + v * 128, 128000 + (v + 1) * 128);
  for (const [k, b] of m) S[k] = await ort.InferenceSession.create(b, { executionProviders: ['wasm'], graphOptimizationLevel: 'all' });
};
const T = (d, dims, t = 'float32') => new ort.Tensor(t, d, dims);
const gauss = (n) => { const x = new Float32Array(n); for (let i = 0; i < n; i += 2) { const r = Math.sqrt(-2 * Math.log(1 - Math.random())), a = 2 * Math.PI * Math.random(); x[i] = r * Math.cos(a); if (i + 1 < n) x[i + 1] = r * Math.sin(a); } return x; };
const dis = async (texte, v, pas, vitesse) => {
  const t = `<fr>${texte.normalize('NFKD')}</fr>`, ids = BigInt64Array.from(Array.from(t, (c) => IDX[c.charCodeAt(0)] ?? -1).filter((x) => x >= 0), BigInt), n = ids.length;
  const id = T(ids, [1, n], 'int64'), masque = T(new Float32Array(n).fill(1), [1, 1, n]), ttl = T(TTL(v), [1, 50, 256]);
  const duree = Object.values(await S.dp.run({ text_ids: id, style_dp: T(DP(v), [1, 8, 16]), text_mask: masque }))[0].data[0] / vitesse;
  const emb = Object.values(await S.te.run({ text_ids: id, style_ttl: ttl, text_mask: masque }))[0], L = Math.ceil(duree * SR / BLOC), lm = T(new Float32Array(L).fill(1), [1, 1, L]);
  let x = T(gauss(DIM * L), [1, DIM, L]);
  for (let k = 0; k < pas; k++) x = Object.values(await S.ve.run({ noisy_latent: x, text_emb: emb, style_ttl: ttl, text_mask: masque, latent_mask: lm, current_step: T(new Float32Array([k]), [1]), total_step: T(new Float32Array([pas]), [1]) }))[0];
  const w = Object.values(await S.vo.run({ latent: x }))[0].data; return w.slice(0, Math.floor(duree * SR));
};
onmessage = async ({ data: { id, texte, voix, pas = 10, vitesse = .93 } }) => {
  try { await (pret ||= charge()); if (!texte) { postMessage({ type: 'pret', id }); return; } const t0 = performance.now(), son = await dis(texte, voix, pas, vitesse); postMessage({ type: 'son', id, son, ms: performance.now() - t0 }, [son.buffer]); }
  catch (e) { postMessage({ type: 'panne', id, message: String(e && e.message || e) }); }
};
