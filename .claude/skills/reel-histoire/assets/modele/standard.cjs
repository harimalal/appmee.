/** Contrôle du « standard Reflex IA » (validé par Hari le 30/11/2026). À lancer après qa.cjs : node standard.cjs <dossier>
 *  Échoue (code 1) si l'un des points obligatoires manque :
 *   1. sous-titres : window.__subs branché, et un sous-titre visible au milieu des phrases ;
 *   2. ouverture jamais figée : au moins 5 éléments animés entre 0,3 s et 0,9 s (un simple zoom de l'image de couverture ne suffit pas) ;
 *   3. captures réelles : au moins 60 % des scènes (hors intro et appel à l'action) montrent une vraie image
 *      (capture, extrait de reel, couverture, photo : tout <img> visible de plus de 200×200 px qui n'est pas un logo) ;
 *   4. couverture : marque, titre et pastille du bas dans la zone sûre de la grille Instagram (y 300 → 1620), via cover-safe.cjs --check. */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); 
(async () => {
  const dir = path.resolve(process.argv[2] || '.'); const fails = [], notes = [];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(dir, 'story.html')); await p.evaluate(() => Promise.all([document.fonts.ready, window.__ready || 0]));
  const at = async t => { await p.evaluate(t => window.__setTime(t), t); await p.evaluate(() => window.__wait && window.__wait()); };
  /* 1 — sous-titres */
  const hasSubs = await p.evaluate(() => typeof window.__subs === 'function');
  if (!hasSubs) fails.push('sous-titres absents (window.__subs non branché : coller commun-ouverture-soustitres.js)');
  else {
    const sents = await p.evaluate(() => window.TIMELINE.scenes.flatMap(sc => sc.sent.map(s => ({ a: s.start, b: s.end }))));
    let ok = 0;
    for (const s of sents) { await at((s.a + s.b) / 2); if (await p.evaluate(() => { const e = document.querySelector('.tx.sub'); return !!e && +getComputedStyle(e).opacity > .5 && e.textContent.trim().length > 0; })) ok++; }
    notes.push(`sous-titres visibles au milieu de ${ok}/${sents.length} phrases`);
    if (ok < sents.length * .8) fails.push(`sous-titres visibles sur seulement ${ok}/${sents.length} phrases`);
  }
  /* 2 — ouverture jamais figée : au moins 5 éléments distincts bougent entre 0,3 s et 0,9 s (zoom seul = figé) */
  const snap = async t => { await at(t); return p.evaluate(() => [...document.querySelectorAll('#stage *')].map(e => { const cs = getComputedStyle(e); return cs.display === 'none' ? '' : cs.transform + '|' + cs.opacity; })); };
  const s1 = await snap(.3), s2 = await snap(.9); const moving = s1.filter((v, i) => v && v !== s2[i]).length;
  notes.push(`ouverture : ${moving} éléments bougent entre 0,3 s et 0,9 s (minimum 5)`);
  if (moving < 5) fails.push(`ouverture figée : seulement ${moving} élément(s) animé(s) dans la 1re seconde → introCover (couverture en calques)`);
  /* 3 — captures réelles sur quasiment chaque scène */
  const scenes = await p.evaluate(() => window.REEL.scenes.map(s => ({ id: s.id, a: s.start, b: s.end })));
  const body = scenes.filter(s => !/^(intro|cta)$/.test(s.id)); const withReal = [];
  for (const s of body) {
    let found = false;
    for (const f of [.35, .6, .85]) { await at(s.a + (s.b - s.a) * f);
      found = await p.evaluate(() => [...document.querySelectorAll('#stage img')].some(i => { if (/assets\/logos\//.test(i.getAttribute('src') || '')) return false;
        const r = i.getBoundingClientRect(); if (r.width < 200 || r.height < 200 || r.bottom < 0 || r.top > 1920) return false;
        let n = i, op = 1; while (n && n !== document.body) { const cs = getComputedStyle(n); if (cs.display === 'none' || cs.visibility === 'hidden') return false; op *= +cs.opacity; n = n.parentElement; } return op > .5; }));
      if (found) break; }
    if (found) withReal.push(s.id);
  }
  const ratio = body.length ? withReal.length / body.length : 1;
  notes.push(`captures réelles : ${withReal.length}/${body.length} scènes (${Math.round(ratio * 100)} %) — sans : ${body.filter(s => !withReal.includes(s.id)).map(s => s.id).join(', ') || 'aucune'}`);
  if (ratio < .6) fails.push(`trop peu de captures réelles : ${Math.round(ratio * 100)} % des scènes (minimum 60 %)`);
  await b.close();
  /* 4 — couverture visible en entier dans la grille du profil Instagram (zone sûre y 300 → 1620) */
  if (fs.existsSync(path.join(dir, 'cover.html')) && fs.existsSync(path.join(__dirname, 'cover-safe.cjs')) || fs.existsSync(path.join(dir, 'cover-safe.cjs'))) {
    const cs = fs.existsSync(path.join(dir, 'cover-safe.cjs')) ? path.join(dir, 'cover-safe.cjs') : path.join(__dirname, 'cover-safe.cjs');
    const r = require('child_process').spawnSync('node', [cs, dir, '--check'], { encoding: 'utf8' }); const line = (r.stdout || '').trim().split('\n').pop();
    notes.push('couverture : ' + line.replace(/^.*? : /, ''));
    if (r.status !== 0) fails.push('couverture coupée sur la grille Instagram : marque, titre ou pastille hors de la zone sûre (y 300 → 1620). Concevoir cover.html dans la zone, ou lancer node cover-safe.cjs . pour la version de la grille');
  }
  notes.forEach(n => console.log('· ' + n));
  if (fails.length) { console.log('\nSTANDARD NON RESPECTÉ :'); fails.forEach(f => console.log(' - ' + f)); process.exit(1); }
  console.log('\nSTANDARD OK : ouverture animée, sous-titres, captures réelles.');
})();
