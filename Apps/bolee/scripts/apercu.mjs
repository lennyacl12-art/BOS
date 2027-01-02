// Regroupe l'export web (npx expo export -p web) en une seule page : apercu/index.html
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
const js = 'dist/_expo/static/js/web/';
let code = readFileSync(js + readdirSync(js).find((f) => f.endsWith('.js')), 'utf8');
code = code.replace(/"\/?(assets\/node_modules\/[^"]+\.ttf)"/g, (_, f) => `"data:font/ttf;base64,${readFileSync('dist/' + f).toString('base64')}"`);
if (/assets\/node_modules[^"]+ttf/.test(code)) throw new Error('police non intégrée');
code = code.replace(/<\/script/gi, '<\\/script');
mkdirSync('apercu', { recursive: true });
writeFileSync('apercu/index.html', `<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Bolée, prototype</title>
<meta name="claude:search" content="Prototype cliquable d'une application mobile de suivi des repas et des calories, en français. On crée un profil, on note ce qu'on mange en portions de la main, et un bol bleu et blanc se remplit dans la journée. Comprend un écran d'abonnement simulé, sans paiement. Compteur de calories, journal alimentaire.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>html,body{height:100%;margin:0}body{overflow:hidden;background:#1B3FAB;color-scheme:light}#root{display:flex;height:100%;flex:1}:focus-visible{outline:3px solid #FFC93C;outline-offset:2px}</style></head>
<body><noscript>Cette application a besoin de JavaScript.</noscript><div id="root"></div><script>${code}</script></body></html>`);
