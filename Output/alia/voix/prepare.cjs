// Fabrique les sons livrés avec Alia. node prepare.cjs plan.json  (plan : [{fichier, de, a, parts, nom}], secondes dans le wav de Google)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), A = path.join(__dirname, '..'), H = path.join(A, 'index.html'); let h = fs.readFileSync(H, 'utf8');
const code = h.slice(h.indexOf("const HAUT = "), h.indexOf('let parole = 0,')).replace(/const VOIXPS = String\.raw`[^`]*`;/, ''), f = new Function(code + ';return { prononce, empreinte, sonPur, monte, enWav, SR };')(), prets = {};
for (const x of JSON.parse(fs.readFileSync(process.argv[2]))) {
  const p = f.sonPur(new Uint8Array(fs.readFileSync(x.fichier))), t = x.parts.map(f.prononce), id = f.empreinte(t.join('\n\n')), w = p.w.slice(x.de * p.sr, x.a ? x.a * p.sr : undefined), t0 = Date.now(), r = f.monte({ w, sr: p.sr }, t);
  const tmp = `/tmp/claude-0/s/801992184202/scratchpad/voix/${x.nom}.wav`; fs.writeFileSync(tmp, f.enWav(r.w)); execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', tmp, '-c:a', 'libmp3lame', '-b:a', '96k', path.join(A, 'sons', x.nom + '.mp3')]);
  prets[id] = { f: `sons/${x.nom}.mp3`, m: r.m.map((v) => +v.toFixed(2)) }; console.log(x.nom, id, (r.w.length / f.SR).toFixed(1) + ' s', prets[id].m.join(' '), (Date.now() - t0) + ' ms', t.join(' ').length + ' car');
}
h = h.replace(/\/\*PRETS\*\/.*?\/\*FIN\*\//, () => '/*PRETS*/' + JSON.stringify(prets) + '/*FIN*/'); fs.writeFileSync(H, h);
