/* ===== reel n°3 v7 « Carrousels » (14/12/2026) — règles HOOKS_ET_STRUCTURES.md : ouverture 0,7 s, hook résultat d'abord dès 0,8 s,
   structure S3 avant/après, payoff = retour à l'image du hook (boucle), CTA « Commente carrousel ».
   Vrai : les 11 slides du carrousel n°5 (0,82 € d'images, LOG_CARROUSELS_IA.md), l'article source (capture reflex-ia.com), les 4 essais et 55 % du 1er carrousel
   (ETUDE_MODELES_IMAGE.md §4), les modèles de Hari (references/). Mis en scène : terminal Claude Code, champ de commentaire. ===== */
OUV.pillY = 1330;
const YE3 = '#FFE600', RED7 = '#E5383B', GRN7 = '#0E8F5F', VIO7 = '#6C5CE7', MONO7 = "'JetBrains Mono',ui-monospace,Menlo,Consolas,monospace";
ORIG.hook = ['#F1EFFD', 'rgba(108,92,231,.16)', 'rgba(255,214,0,.14)'];
ORIG.avant = ['#FBF0EE', 'rgba(229,56,59,.13)', 'rgba(108,92,231,.10)'];
ORIG.systeme = ['#F1EFFD', 'rgba(108,92,231,.14)', 'rgba(59,139,212,.10)'];
ORIG.payoff = ['#EAF7F1', 'rgba(14,143,95,.15)', 'rgba(255,214,0,.12)'];
const SL7 = (c, i) => `assets/slides/c${c}-${String(i).padStart(2, '0')}.jpg`;
const rise7 = (e, t, a, dy = 120) => { const p = P(t, a, .45); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${((1 - eoBack(p)) * dy).toFixed(1)}px) scale(${(.92 + .08 * eoBack(p)).toFixed(3)})`; e.style.visibility = p <= 0 ? 'hidden' : 'visible'; };
const pop7 = (e, t, a, rot = 0) => { const p = P(t, a, .4); e.style.opacity = cl(p * 3); e.style.transform = `scale(${(.3 + .7 * eoBack(p)).toFixed(3)}) rotate(${(rot + (1 - eo(p)) * -20).toFixed(1)}deg)`; e.style.visibility = p <= 0 ? 'hidden' : 'visible'; };

/* visionneuse du vrai carrousel n°5 (pleine hauteur) : bande de 11 slides 800 × 1000, points, compteur ; zoom(k, z) recadre */
function viewer7(root) {
  const VX = 140, VY = 450, VW = 800, VH = 1000;
  const fr = bx(root, VX, VY, VW, VH, 'border-radius:26px;overflow:hidden;background:#000;box-shadow:0 34px 80px rgba(20,15,50,.35)'); fr.dataset.bleed = ''; fr.style.zIndex = 4; fr.style.transformOrigin = '50% 50%';
  const zw = bx(fr, 0, 0, VW, VH); zw.style.transformOrigin = '0% 0%'; const strip = bx(zw, 0, 0, VW * 11, VH);
  for (let i = 0; i < 11; i++) { const im = img(strip, SL7(5, i + 1)); im.style.cssText += `;position:absolute;left:${i * VW}px;top:0;width:${VW}px;height:${VH}px;object-fit:cover`; }
  const cnt = ui(fr, '1 / 11', VW - 170, 24, 146, 56, 'justify-content:center;border-radius:28px;background:rgba(15,16,32,.72);font:800 28px/1 var(--font);color:#fff;white-space:nowrap');
  return { fr, set(k, z = 1, ox = 0, oy = 0) { strip.style.transform = `translateX(${(-k * VW).toFixed(1)}px)`; cnt.textContent = (Math.min(10, Math.round(k)) + 1) + ' / 11';
    zw.style.transform = `scale(${z.toFixed(4)})`; fr.style.transform = `scale(${(1 + .03 * (z - 1) / .3).toFixed(4)})`; } };
}
/* étiquette de prix (jaune) */
const prix7 = (root, x, y) => { const e = bx(root, x, y, 330, 130, `border-radius:65px;background:${YE3};box-shadow:0 18px 44px rgba(0,0,0,.35)`); e.style.zIndex = 9; e.dataset.bleed = '';
  ui(e, '0,82 €', 0, 0, 330, 130, 'justify-content:center;font:900 72px/1 var(--font);color:#0F1020;letter-spacing:-.03em;white-space:nowrap'); return e; };
/* pages tournées une à une : n pages à partir de a, une toutes les « step » s */
const pages7 = (t, a, step, n) => { let k = 0; for (let i = 0; i < n; i++) k += io(P(t, a + i * step, Math.min(.22, step * .8))); return k; };
const kc1 = (s, col) => `<span style="color:${col}">${s}</span>`;
const PENCIL = '<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M20 80l6-22 40-40 16 16-40 40z" fill="#fff" stroke="#0F1020" stroke-width="5" stroke-linejoin="round"/><path d="M60 24l16 16" stroke="#0F1020" stroke-width="5"/><path d="M14 14l72 72M86 14L14 86" stroke="#E5383B" stroke-width="10" stroke-linecap="round"/></svg>';

/* ----- 0 — ouverture (0,7 s) : la couverture en calques ----- */
scene('intro', [], introCover);

/* ----- 1 — hook : le vrai carrousel défile plein cadre, s'arrête sur la couverture, grand zoom + 0,82 € ; « pas dessiné » : crayon barré ----- */
scene('hook', ["Moins d'1 € d'images", 'Pas dessiné à la main'], (root, m) => {
  const s = S(m, 's0'), tE = wt(s, 'euro'), tM = wt(s, 'moins'), tD = wt(s, 'dessin');
  const hd = titres(root, [['Moins d\'1 € d\'images', m.start + .05], ['Pas ' + kc('dessiné', RED7) + ' à la main', tD - .35]]);
  const V = viewer7(root), pr = prix7(root, 600, 1180);
  const pen = bx(root, 70, 1130, 210, 210, 'border-radius:50%;background:#0F1020;padding:34px;box-shadow:0 16px 40px rgba(0,0,0,.35)'); pen.innerHTML = PENCIL; pen.style.zIndex = 9; pen.dataset.bleed = '';
  ev('whoosh', m.start + .05, { dur: .5 }); for (let i = 0; i < 6; i++) ev('tick', m.start + .1 + i * .22, { f: 2200, amp: .3 }); ev('thump', tM, { amp: .7 }); ev('ding', tE, { f: 1318 }); ev('pop', tD - .1);
  return t => { hd(t);
    const z = io(P(t, tM, .7)), st = Math.max(.08, (tM - m.start - .55) / 10); V.set(pages7(t, m.start + .05, st, 10) * (1 - io(P(t, tM - .35, .3))), 1 + .25 * z);
    pop7(pr, t, tE - .05, -6); pr.style.transform += ` rotate(${(2 * Math.sin(t * 4)).toFixed(2)}deg)`;
    pop7(pen, t, tD - .1, 8); };
});

/* ----- 2 — avant : le 1er carrousel, Claude Code sans méthode, 4 vrais essais, 55 % des crédits partis en essais ----- */
scene('avant', ['Mon 1er carrousel', '55 % des crédits en essais'], (root, m) => {
  const s = S(m, 's1'), tMo = wt(s, 'moiti'), tEs = wt(s, 'essai');
  const hd = titres(root, [['Mon ' + kc('1er', VIO7) + ' carrousel', s.start - .1], [kc('55 %', RED7) + ' des crédits en essais', tMo - .1]]);
  const T = bx(root, 40, 450, 1000, 1000, 'border-radius:30px;background:#16161E;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.35)'); T.dataset.bleed = ''; T.style.zIndex = 4;
  logoAt(T, 'claude', 30, 24, 50); ui(T, 'Claude Code', 96, 20, 500, 58, `font:700 34px/1 ${MONO7};color:#F0EEE6;white-space:nowrap`); bx(T, 0, 96, 1000, 2, 'background:#2C2C3A');
  const line = (y, html, fs = 34) => ui(T, html, 34, y, 940, 60, `font:600 ${fs}px/1.2 ${MONO7};color:#E6E6F0;white-space:pre`);
  const pr = line(130, '', 34);
  const TRY = [['Essai 1 · images style argile', 'refusées', '#FF6B6B'], ['Essai 2 · images HTML', 'refusées', '#FF6B6B'], ['Essai 3 · gpt-image-2', 'trop chères', '#FFB547'], ['Essai 4 · sunburst', 'retenues', '#5BD68F']];
  const tries = TRY.map(([a, b, c], i) => line(230 + i * 86, `<span style="color:#9AD1FF">●</span> ${a}  <span style="color:${c}">${b}</span>`, 32));
  const ga = bx(T, 34, 620, 932, 300, 'border-radius:24px;background:#23232F;border:2px solid #3A3A4C');
  ui(ga, 'Crédits partis en essais', 34, 30, 600, 60, 'font:800 38px/1 var(--font);color:#F0EEE6;white-space:nowrap'); const gv = ui(ga, '0 %', 620, 22, 270, 76, 'justify-content:flex-end;font:900 72px/1 var(--font);color:#FF6B6B;white-space:nowrap');
  const gb = bx(ga, 34, 140, 864, 64, 'border-radius:32px;background:#3A3A4C;overflow:hidden'), gf = bx(gb, 0, 0, 864, 64, 'background:#FF6B6B;transform-origin:0 50%');
  ui(ga, 'premier carrousel', 34, 226, 600, 40, `font:600 28px/1 ${MONO7};color:#8C8FA8;white-space:nowrap`);
  const tT = TRY.map((_, i) => s.start + .45 + i * Math.max(.18, (tMo - s.start - .6) / 4));
  ev('whoosh', s.start - .1, { dur: .5 }); tT.forEach((a, i) => ev(i < 3 ? 'thump' : 'ding', a, i < 3 ? { amp: .35 } : { f: 1568 })); ev('whoosh', tMo, { dur: .4 }); ev('thump', tEs, { amp: .6 });
  return t => { hd(t); rise7(T, t, m.start, 80);
    typeIn(pr, '> Fais-moi un carrousel', t, s.start, s.start + .5);
    tries.forEach((e, i) => { const p = P(t, tT[i], .25); e.style.opacity = cl(p * 3); e.style.transform = `translateX(${((1 - eo(p)) * 40).toFixed(1)}px)`; e.style.visibility = t < tT[i] - .02 ? 'hidden' : 'visible'; });
    const gp = io(P(t, tMo, .9)); gf.style.transform = `scaleX(${(.55 * gp).toFixed(3)})`; gv.textContent = Math.round(55 * gp) + ' %';
    ga.style.transform = `scale(${(1 + .05 * Math.sin(Math.PI * P(t, tEs, .4))).toFixed(3)})`; };
});

/* ----- 3 — le système : une fenêtre à onglets (Article → Claude Code → Slides → Modèle), le curseur pixel jaune clique les onglets ----- */
scene('systeme', ['Je donne un article', 'Angle, texte, images', '11 slides générées', 'Ma charte, mon modèle'], (root, m) => {
  const s2 = S(m, 's2'), s3 = S(m, 's3'), s4 = S(m, 's4'), tAn = wt(s3, 'angle'), tEc = wt(s3, 'crit'), tIm = wt(s3, 'images'), tCh = wt(s4, 'charte'), tMod = wt(s4, 'mod');
  const hd = titres(root, [['Je donne un ' + kc('article', VIO7), s2.start - .1], ['Angle, texte, ' + kc('images', VIO7), s3.start - .1], [kc('11 slides', VIO7) + ' générées', tIm - .1], ['Ma charte, mon ' + kc('modèle', VIO7), s4.start - .1]]);
  const W = tabWin(root, 40, 450, 1000, 1000, [{ n: 'Article', k: 'chrome' }, { n: 'Claude Code', k: 'claude', dark: true }, { n: 'Slides' }, { n: 'Modèle' }]);
  const times = [m.start, s3.start - .05, tIm - .05, s4.start - .05];
  /* onglet 0 : le vrai article */
  const p0 = W.panes[0]; const url = bx(p0, 20, 18, 960, 60, 'border-radius:30px;background:#F1F0F6;border:2px solid #E4E2EE');
  ui(url, 'reflex-ia.com/blog/agents-code-ia-autonomes…', 26, 0, 900, 60, 'font:600 27px/1 var(--font);color:#3D3D52;white-space:nowrap');
  const pv = bx(p0, 0, 96, 1000, 818, 'overflow:hidden'), art = capture(pv, 'assets/shots/article.jpg', 0, 0, 1000, 1280, 6436, 'border-radius:0;box-shadow:none');
  /* onglet 1 : Claude Code */
  const p1 = W.panes[1]; const L1 = (y, html, fs = 33) => ui(p1, html, 34, y, 940, 60, `font:600 ${fs}px/1.2 ${MONO7};color:#E6E6F0;white-space:pre`);
  const cmd = L1(40, '', 31);
  const LS = [['<span style="color:#9AD1FF">●</span> Lit l\'article', s3.start + .2], ['<span style="color:#5BD68F">Angle</span>  déléguer le code, garder l\'idée', tAn], ['<span style="color:#5BD68F">Texte</span>  11 slides écrites', tEc], ['<span style="color:#5BD68F">Images</span> en cours…', tIm - .25]].map(([h, a], i) => ({ e: L1(150 + i * 90, h), a }));
  /* onglet 2 : les 11 vraies slides du carrousel n°5 qui sortent une à une */
  const p2 = W.panes[2]; const GS = Array.from({ length: 11 }, (_, i) => { const g = bx(p2, 40 + (i % 4) * 232, 30 + Math.floor(i / 4) * 290, 216, 270, 'border-radius:10px;overflow:hidden;box-shadow:0 8px 20px rgba(20,15,50,.18)'); const im = img(g, SL7(5, i + 1)); im.style.cssText += ';width:100%;height:100%;object-fit:cover;display:block'; return g; });
  const giv = i => tIm + .05 + i * Math.max(.07, (s4.start - tIm - .4) / 11);
  /* onglet 3 : le modèle de Hari + charte */
  const p3 = W.panes[3];
  const R1 = capture(p3, 'assets/refs/06-reunions-ia-slide-1-couverture.jpg', 60, 60, 520, 1080, 1350), R2 = capture(p3, 'assets/refs/07-reunions-ia-slide-2-trois-outils.jpg', 480, 150, 440, 1080, 1350, 'transform:rotate(4deg)');
  const chips = [['charte.md', tCh], ['modèle', tMod]].map(([n, a], i) => ({ e: pastille(p3, n, 120 + i * 380, 760, 320, i ? VIO7 : GRN7, 34), a }));
  const tab = i => W.tabXY(i);
  const clicks = [1, 2, 3].map(i => ({ t: times[i] - .02, x: tab(i)[0], y: tab(i)[1] }));
  const cur = makeHand(root, handPath({ t: m.start, x: 760, y: 1200 }, clicks, { t: m.end, x: 700, y: 1100 }), clicks.map(c => c.t));
  ev('whoosh', m.start, { dur: .5 }); clicks.forEach(c => ev('tick', c.t, { f: 1500 })); LS.forEach(({ a }) => ev('tick', a, { f: 2600, amp: .3 })); GS.forEach((_, i) => ev('pop', giv(i), { amp: .22 })); chips.forEach(({ a }) => ev('ding', a, { f: 1318 }));
  return t => { hd(t); W.upd(t, times); cur.upd(t);
    art.b.style.transform = `translateY(${(-lerp(0, 900, io(P(t, m.start + .2, s3.start - m.start - .3)))).toFixed(1)}px)`;
    typeIn(cmd, '> Carrousel de : reflex-ia.com/blog/agents-code…', t, s3.start, s3.start + .7);
    LS.forEach(({ e, a }) => { const p = P(t, a, .25); e.style.opacity = cl(p * 3); e.style.transform = `translateX(${((1 - eo(p)) * 40).toFixed(1)}px)`; e.style.visibility = t < a - .02 ? 'hidden' : 'visible'; });
    GS.forEach((g, i) => { const p = P(t, giv(i), .3); g.style.opacity = cl(p * 3); g.style.transform = `translateY(${((1 - eoBack(p)) * 60).toFixed(1)}px) scale(${(.85 + .15 * eoBack(p)).toFixed(3)})`; g.style.visibility = t < giv(i) - .02 ? 'hidden' : 'visible'; });
    chips.forEach(({ e, a }) => pastilleUpd(e, t, a)); };
});

/* ----- 4 — payoff : retour au vrai carrousel (même cadre que le hook = boucle), prêt à publier ; « comme celui-ci » : couverture + 0,82 € ----- */
scene('payoff', ['Prêt à publier', 'Comme celui-ci'], (root, m) => {
  const s = S(m, 's5'), tC = wt(s, 'comme');
  const hd = titres(root, [['Prêt à ' + kc('publier', GRN7), s.start - .1], ['Comme ' + kc('celui-ci', VIO7), tC - .1]]);
  const V = viewer7(root), pr = prix7(root, 600, 1180);
  const ok = bx(root, 80, 1180, 330, 110, `border-radius:55px;background:${GRN7};box-shadow:0 16px 40px rgba(14,143,95,.45)`); ok.style.zIndex = 9; ok.dataset.bleed = '';
  ui(ok, 'Prêt ✓', 0, 0, 330, 110, 'justify-content:center;font:900 54px/1 var(--font);color:#fff;white-space:nowrap');
  ev('whoosh', m.start, { dur: .5 }); ev('ding', s.start + .5, { f: 1568 }); ev('whoosh', tC - .1, { dur: .5 }); ev('thump', tC + .3, { amp: .7 });
  return t => { hd(t);
    const back = io(P(t, tC - .1, .5)), z = io(P(t, tC + .1, .6));
    const k = (3 + pages7(t, m.start + .1, Math.max(.2, (tC - m.start - .4) / 7), 7)) * (1 - back);
    V.set(k, 1 + .25 * z);
    rise7(ok, t, s.start + .3, 80); ok.style.opacity = cl(+ok.style.opacity * (1 - z));
    pop7(pr, t, tC + .3, -6); };
});

/* ----- 5 — appel : commenter « carrousel » (champ de commentaire, le curseur pixel jaune clique Publier) ----- */
scene('cta', ['Commente « carrousel »', 'Je t\'envoie le système'], (root, m) => {
  const s = S(m, 's6'), tS = wt(s, 'envoie');
  const hd = titres(root, [['Commente « ' + kc('carrousel', YE3) + ' »', s.start - .1], ['Je t\'envoie le ' + kc('système', YE3), tS - .1]]);
  const card = bx(root, 60, 620, 960, 260, 'border-radius:40px;background:#fff;box-shadow:0 24px 60px rgba(0,0,0,.4)'); card.style.zIndex = 5; card.dataset.bleed = '';
  bx(card, 40, 80, 100, 100, 'border-radius:50%;background:conic-gradient(#FEDA75,#FA7E1E,#D62976,#962FBF,#4F5BD5,#FEDA75)');
  const fld = bx(card, 170, 70, 560, 120, 'border-radius:60px;background:#F1F0F6;border:3px solid #E4E2EE');
  const ty = ui(fld, '', 40, 0, 500, 120, 'font:800 54px/1 var(--font);color:#0F1020;white-space:nowrap');
  const btn = ui(card, 'Publier', 750, 70, 180, 120, `justify-content:center;font:900 44px/1 var(--font);color:#0095F6;white-space:nowrap`);
  const sent = bx(root, 60, 960, 960, 200, 'border-radius:40px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25)'); sent.style.zIndex = 5;
  logoAt(sent, 'claude', 40, 50, 100); ui(sent, 'Le système arrive en message', 170, 0, 760, 200, 'font:800 46px/1.1 var(--font);color:#fff;white-space:nowrap');
  const tK = Math.min(tS - .05, s.start + 1.0);
  const cur = makeHand(root, handPath({ t: s.start, x: 900, y: 1400 }, [{ t: tK, x: 840, y: 750 }], { t: m.end, x: 880, y: 820 }), [tK]);
  ev('pop', s.start); ticks(s.start + .15, 8, 2400); ev('tick', tK, { f: 1500 }); ev('ding', tK + .1, { f: 1318 }); ev('whoosh', tS, { dur: .45 });
  return t => { hd(t); rise7(card, t, m.start, 80); cur.upd(t);
    typeIn(ty, 'carrousel', t, s.start + .1, s.start + .7); btn.style.color = t >= tK ? '#0F1020' : '#0095F6';
    rise7(sent, t, tK + .2, 80); };
});
