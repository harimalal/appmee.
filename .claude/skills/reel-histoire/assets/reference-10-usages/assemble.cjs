/* Assemble story.html : gabarit du skill (jusqu'au commentaire « reel n°N ») + calques + module commun + briques + scenes20-body.js + pilotage temporel.
   Usage : node assemble.cjs   (après layers.cjs et plan.py) */
const fs = require('fs'); const path = require('path');
const SK = '/home/user/appmee./.claude/skills/reel-histoire/assets/modele';
const tpl = fs.readFileSync(path.join(SK, 'story.template.html'), 'utf8');
const iA = tpl.indexOf('/* ===== reel n°N — À REMPLIR'), iB = tpl.indexOf('/* ---------- pilotage temporel');
if (iA < 0 || iB < 0) throw new Error('marqueurs du gabarit introuvables');
const s18 = fs.readFileSync(path.join(__dirname, '..', '2026-11-30_reel-vendre-affaires-ia', 'scenes18.js'), 'utf8');
const a = s18.indexOf('/* Briques « écrans qui travaillent »'), b = s18.indexOf('/* ----- 0 — ouverture');
if (a < 0 || b < 0) throw new Error('briques du n°18 introuvables');
const layers = fs.readFileSync(path.join(__dirname, 'assets', 'layers', 'layers.json'), 'utf8').trim();
const commun = fs.readFileSync(path.join(SK, 'commun-ouverture-soustitres.js'), 'utf8');
const body = fs.readFileSync(path.join(__dirname, 'scenes20-body.js'), 'utf8');
const head = `/* ===== reel n°20 — « 10 façons d'utiliser Claude ». Standard Reflex IA. ===== */\nconst LAYERS = ${layers};\n`;
let html = tpl.slice(0, iA) + head + commun + '\n' + s18.slice(a, b) + '\n' + body + '\n' + tpl.slice(iB);
html = html.replace('<title>Reel n°N</title>', '<title>Reel n°20 — 10 façons d’utiliser Claude</title>');
fs.writeFileSync(path.join(__dirname, 'story.html'), html); console.log('story.html', html.length, 'octets');
