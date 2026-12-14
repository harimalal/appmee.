/** Couverture « grille Instagram » (retour de Hari, 30/11/2026) : node cover-safe.cjs <dossier> [--check]
 *  Sur le profil Instagram, la grille n'affiche que le CENTRE de la couverture 1080 × 1920 :
 *    - grille 3:4 (actuelle) : y de 240 à 1680 ; ancienne grille 4:5 : y de 285 à 1635.
 *  Tout le contenu (marque REFLEX·IA, titre, vignettes, pastille du bas) doit donc tenir dans la ZONE SÛRE : y 300 → 1620, x 40 → 1040.
 *  - Mesure l'emprise réelle de tout ce qui n'est pas le décor (.ph, .voile, .circ, .clip3d, .topfade, .fade…).
 *  - --check : mesure seulement ; code de sortie 1 si le contenu sort de la zone sûre.
 *  - sans --check : ramène le contenu dans la zone sûre et écrit out/couverture.png (1080 × 1920), out/couverture-grille.png (3:4),
 *    out/couverture-4x5.png et out/couverture-carre.png.
 *      · couverture à photo (pas de décor fixe) : tout le contenu est réduit d'un bloc, centré à y = 960 ;
 *      · couverture à mosaïque (.clip3d) : seuls les groupes de contenu hors zone sont déplacés (marque + titre vers le bas, pastille vers le haut),
 *        réduits au minimum pour ne pas empiéter sur la mosaïque, qui ne bouge pas.
 *  Pour les NOUVELLES couvertures : concevoir directement dans la zone sûre (marque à y ≥ 300, pastille du bas finissant avant y = 1620). */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const SAFE = { x0: 40, x1: 1040, y0: 300, y1: 1620 };
const DECOR = '.ph,.voile,.scrim,.circ,.circ2,.clip3d,.topfade,.fade,.kw';   /* .kw : bandes de mots-clés qui défilent, coupées sur les côtés exprès */
(async () => {
  const dir = path.resolve(process.argv[2] || '.'); const checkOnly = process.argv.includes('--check');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(dir, 'cover.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
  /* emprise de chaque enfant direct de #c (hors décor) : textes, images, fonds colorés des descendants */
  const measure = () => p.evaluate(DECOR => {
    const out = [];
    [...document.getElementById('c').children].forEach((ch, idx) => {
      if (ch.matches(DECOR)) return; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      const add = r => { if (r.width < 2 || r.height < 2) return; x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); };
      for (const e of [ch, ...ch.querySelectorAll('*')]) {
        const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) continue;
        for (const n of e.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const r = document.createRange(); r.selectNodeContents(n); add(r.getBoundingClientRect()); }
        if (e.tagName === 'IMG' || e.tagName === 'svg') add(e.getBoundingClientRect());
        const bg = cs.backgroundColor; if ((bg && bg !== 'rgba(0, 0, 0, 0)') || cs.backgroundImage !== 'none') add(e.getBoundingClientRect());
      }
      if (x1 > x0) out.push({ idx, x0, y0, x1, y1 });
    });
    const hasDecor = !!document.querySelector('.clip3d,.circ');
    return { items: out, hasDecor };
  }, DECOR);
  const union = it => it.reduce((a, r) => ({ x0: Math.min(a.x0, r.x0), y0: Math.min(a.y0, r.y0), x1: Math.max(a.x1, r.x1), y1: Math.max(a.y1, r.y1) }), { x0: 1e9, y0: 1e9, x1: -1e9, y1: -1e9 });
  const m = await measure(); const u0 = union(m.items);
  const inSafe = u => u.x0 >= SAFE.x0 - 1 && u.x1 <= SAFE.x1 + 1 && u.y0 >= SAFE.y0 - 1 && u.y1 <= SAFE.y1 + 1;
  const ok = inSafe(u0); const r = n => Math.round(n);
  console.log(`${path.basename(dir)} : contenu x ${r(u0.x0)}→${r(u0.x1)}, y ${r(u0.y0)}→${r(u0.y1)} · zone sûre x ${SAFE.x0}→${SAFE.x1}, y ${SAFE.y0}→${SAFE.y1} · ${ok ? 'OK' : 'HORS ZONE (coupé sur la grille)'}`);
  if (checkOnly) { await b.close(); process.exit(ok ? 0 : 1); }
  let note = 'inchangée';
  if (!ok) {
    /* 1) groupes verticaux : on regroupe les blocs séparés de moins de 200 px */
    const sorted = [...m.items].sort((a, c) => a.y0 - c.y0); const groups = [];
    sorted.forEach(it => { const g = groups[groups.length - 1]; if (g && it.y0 - g.u.y1 < 200) { g.items.push(it); g.u = union(g.items); } else groups.push({ items: [it], u: union([it]) }); });
    const plans = [];
    if (!m.hasDecor) {
      /* couverture à photo : un seul bloc, réduit et centré */
      const w = u0.x1 - u0.x0, h = u0.y1 - u0.y0, s = Math.min(1, (SAFE.x1 - SAFE.x0) / w, (SAFE.y1 - SAFE.y0) / h);
      plans.push({ items: m.items, s, dx: 540 - s * (u0.x0 + u0.x1) / 2, dy: 960 - s * (u0.y0 + u0.y1) / 2 });
    } else {
      /* couverture à mosaïque : on corrige seulement les groupes hors zone */
      groups.forEach((g, i) => {
        const { x0, y0, x1, y1 } = g.u; const next = groups[i + 1], prev = groups[i - 1];
        if (y0 < SAFE.y0) {            /* en haut : descendre à y = 300 ; la mosaïque (.clip3d, .topfade) descend du même pas, pour que le titre ne passe pas dessus */
          const s = Math.min(1, (SAFE.x1 - SAFE.x0) / (x1 - x0));
          plans.push({ items: g.items, s, dx: 540 - s * 540, dy: SAFE.y0 - s * y0, moveDecor: true });
        } else if (y1 > SAFE.y1) {     /* en bas : remonter pour finir à y = 1620 */
          const s = Math.min(1, (SAFE.y1 - Math.max(y0 - 60, prev ? prev.u.y1 + 20 : 0)) / (y1 - y0 + 0), (SAFE.x1 - SAFE.x0) / (x1 - x0));
          plans.push({ items: g.items, s, dx: 540 - s * 540, dy: SAFE.y1 - s * y1 });
        }
      });
    }
    await p.evaluate(plans => { const c = document.getElementById('c'); const kids = [...c.children];
      plans.forEach(pl => { const wrap = document.createElement('div');
        const z = Math.max(0, ...pl.items.map(it => parseInt(getComputedStyle(kids[it.idx]).zIndex) || 0));   /* le bloc garde son ordre d'empilement */
        wrap.style.cssText = `position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:${z};transform-origin:0 0;transform:translate(${pl.dx}px,${pl.dy}px) scale(${pl.s})`;
        pl.items.forEach(it => wrap.appendChild(kids[it.idx])); c.appendChild(wrap);
        if (pl.moveDecor) c.querySelectorAll('.clip3d,.topfade').forEach(e => { e.style.translate = `0px ${pl.dy}px`; }); }); }, plans);
    const m1 = await measure(); const u1 = union(m1.items);
    note = `${m.hasDecor ? 'groupes corrigés' : 'bloc réduit à ' + Math.round(plans[0].s * 100) + ' %'} ; nouvelle emprise y ${r(u1.y0)}→${r(u1.y1)} (${inSafe(u1) ? 'dans la zone sûre' : 'ENCORE HORS ZONE'})`;
  }
  fs.mkdirSync(path.join(dir, 'out'), { recursive: true });
  await p.screenshot({ path: path.join(dir, 'out', 'couverture.png') });
  await p.screenshot({ path: path.join(dir, 'out', 'couverture-grille.png'), clip: { x: 0, y: 240, width: 1080, height: 1440 } });
  await p.screenshot({ path: path.join(dir, 'out', 'couverture-4x5.png'), clip: { x: 0, y: 285, width: 1080, height: 1350 } });
  await p.screenshot({ path: path.join(dir, 'out', 'couverture-carre.png'), clip: { x: 0, y: 420, width: 1080, height: 1080 } });
  console.log('  couverture ' + note); await b.close();
})();
