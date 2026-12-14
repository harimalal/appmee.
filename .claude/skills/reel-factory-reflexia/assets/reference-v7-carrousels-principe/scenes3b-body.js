/* ===== reel n°3b « Carrousels : le principe expliqué » (14/12/2026) — règles HOOKS_ET_STRUCTURES.md : ouverture 0,7 s, hook résultat d'abord dès 0,8 s,
   structure S3 avant/après, payoff = retour à l'image du hook (boucle), CTA « Commente carrousel ».
   Vrai : les 11 slides du carrousel n°5 (0,82 € d'images, LOG_CARROUSELS_IA.md), l'article source (capture reflex-ia.com), les 4 essais et 55 % du 1er carrousel
   (ETUDE_MODELES_IMAGE.md §4), les modèles de Hari (references/). Mis en scène : terminal Claude Code, champ de commentaire. ===== */
OUV.pillY = 1330;
const YE3 = '#FFE600', RED7 = '#E5383B', GRN7 = '#0E8F5F', VIO7 = '#6C5CE7', MONO7 = "'JetBrains Mono',ui-monospace,Menlo,Consolas,monospace";
ORIG.hook = ['#F1EFFD', 'rgba(108,92,231,.16)', 'rgba(255,214,0,.14)'];
ORIG.avant = ['#FBF0EE', 'rgba(229,56,59,.13)', 'rgba(108,92,231,.10)'];
ORIG.principe = ['#F1EFFD', 'rgba(108,92,231,.14)', 'rgba(59,139,212,.10)'];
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

/* ----- 2 — l'erreur : « fais-moi un carrousel » tapé tel quel ; mon 1er carrousel : 4 vrais essais, 55 % des crédits en essais ----- */
scene('avant', ['L\'erreur à éviter', '55 % des crédits en essais'], (root, m) => {
  const s1 = S(m, 's1'), s = S(m, 's2'), tMo = wt(s, 'moiti'), tEs = wt(s, 'essais');
  const hd = titres(root, [[kc('L\'erreur', RED7) + ' à éviter', s1.start - .1], [kc('55 %', RED7) + ' des crédits en essais', tMo - .1]]);
  const T = bx(root, 40, 450, 1000, 1000, 'border-radius:30px;background:#16161E;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.35)'); T.dataset.bleed = ''; T.style.zIndex = 4;
  logoAt(T, 'claude', 30, 24, 50); ui(T, 'Claude Code', 96, 20, 500, 58, `font:700 34px/1 ${MONO7};color:#F0EEE6;white-space:nowrap`); bx(T, 0, 96, 1000, 2, 'background:#2C2C3A');
  const line = (y, html, fs = 34) => ui(T, html, 34, y, 940, 60, `font:600 ${fs}px/1.2 ${MONO7};color:#E6E6F0;white-space:pre`);
  const pr = line(130, '', 40);
  const TRY = [['Essai 1 · images style argile', 'refusées', '#FF6B6B'], ['Essai 2 · images HTML', 'refusées', '#FF6B6B'], ['Essai 3 · gpt-image-2', 'trop chères', '#FFB547'], ['Essai 4 · sunburst', 'retenues', '#5BD68F']];
  const tries = TRY.map(([a, b, c], i) => line(230 + i * 86, `<span style="color:#9AD1FF">●</span> ${a}  <span style="color:${c}">${b}</span>`, 32));
  const ga = bx(T, 34, 620, 932, 300, 'border-radius:24px;background:#23232F;border:2px solid #3A3A4C');
  ui(ga, 'Crédits partis en essais', 34, 30, 600, 60, 'font:800 38px/1 var(--font);color:#F0EEE6;white-space:nowrap'); const gv = ui(ga, '0 %', 620, 22, 270, 76, 'justify-content:flex-end;font:900 72px/1 var(--font);color:#FF6B6B;white-space:nowrap');
  const gb = bx(ga, 34, 140, 864, 64, 'border-radius:32px;background:#3A3A4C;overflow:hidden'), gf = bx(gb, 0, 0, 864, 64, 'background:#FF6B6B;transform-origin:0 50%');
  ui(ga, 'premier carrousel', 34, 226, 600, 40, `font:600 28px/1 ${MONO7};color:#8C8FA8;white-space:nowrap`);
  const tT = TRY.map((_, i) => s.start + .3 + i * Math.max(.18, (tMo - s.start - .45) / 4));
  ev('whoosh', m.start, { dur: .5 }); ticks(s1.start + .9, 10, 2400); tT.forEach((a, i) => ev(i < 3 ? 'thump' : 'ding', a, i < 3 ? { amp: .35 } : { f: 1568 })); ev('whoosh', tMo, { dur: .4 }); ev('thump', tEs, { amp: .6 });
  return t => { hd(t); rise7(T, t, m.start, 80);
    typeIn(pr, '> Fais-moi un carrousel', t, s1.start + .9, s1.end);
    pr.style.transform = `scale(${(1 + .08 * Math.sin(Math.PI * P(t, s1.end - .1, .5))).toFixed(3)})`; pr.style.transformOrigin = '0 50%';
    tries.forEach((e, i) => { const p = P(t, tT[i], .25); e.style.opacity = cl(p * 3); e.style.transform = `translateX(${((1 - eo(p)) * 40).toFixed(1)}px)`; e.style.visibility = t < tT[i] - .02 ? 'hidden' : 'visible'; });
    const gp = io(P(t, tMo, .9)); gf.style.transform = `scaleX(${(.55 * gp).toFixed(3)})`; gv.textContent = Math.round(55 * gp) + ' %';
    ga.style.transform = `scale(${(1 + .05 * Math.sin(Math.PI * P(t, tEs, .4))).toFixed(3)})`; };
});

/* ----- 3 — le principe : une chaîne en 6 étapes (schéma qui se construit en haut), chaque étape montrée par une vraie image en dessous ;
   le curseur pixel jaune clique l'étape dite. Faits : SKILL_CAROUSEL_FACTORY_V3.md (étapes 1-7), LOG_CARROUSELS_IA.md (n°5 : 11 slides, 16 générations, 0,82 €). ----- */
scene('principe', ['Le principe : une chaîne', '1 · Un vrai article', '2 · Angle + 11 slides', '3 · Mes modèles', '4 · Une slide = une image', '5 · Relue, sinon refaite', '6 · Les vrais logos'], (root, m) => {
  const SS = [3, 4, 5, 6, 7, 8, 9].map(k => S(m, 's' + k)), s3 = SS[0];
  const st = SS.slice(1).map(s => s.start - .05);
  const hd = titres(root, [['Le ' + kc('principe', VIO7) + ' : une chaîne', s3.start - .1], ['1 · Un vrai ' + kc('article', VIO7), st[0]], ['2 · ' + kc('Angle', VIO7) + ' + 11 slides', st[1]], ['3 · Mes ' + kc('modèles', VIO7), st[2]],
    ['4 · Une slide = ' + kc('une image', VIO7), st[3]], ['5 · Relue, sinon ' + kc('refaite', GRN7), st[4]], ['6 · Les vrais ' + kc('logos', VIO7), st[5]]]);
  /* schéma : 6 étapes reliées */
  const NAMES = ['Article', 'Angle', 'Modèles', 'Image', 'Relue', 'Logos'];
  const ST = bx(root, 40, 450, 1000, 150, 'border-radius:30px;background:#fff;box-shadow:0 20px 50px rgba(20,15,50,.14)'); ST.style.zIndex = 6; ST.style.transformOrigin = '50% 50%'; ST.dataset.bleed = '';
  const cxs = NAMES.map((_, i) => 1000 / 12 * (2 * i + 1));
  const rail = bx(ST, cxs[0], 53, cxs[5] - cxs[0], 8, 'border-radius:4px;background:#E7E5F2'), fill = bx(rail, 0, 0, cxs[5] - cxs[0], 8, `border-radius:4px;background:${VIO7};transform-origin:0 50%`);
  const nodes = NAMES.map((n, i) => { const d = bx(ST, cxs[i] - 42, 15, 84, 84, 'border-radius:50%;background:#F1F0F6;border:4px solid #E4E2EE'); const num = ui(d, String(i + 1), 0, 0, 76, 76, 'justify-content:center;font:900 38px/1 var(--font);color:#8C8FA8');
    const lb = ui(ST, n, cxs[i] - 80, 106, 160, 34, 'justify-content:center;font:800 25px/1 var(--font);color:#8C8FA8;white-space:nowrap'); return { d, num, lb }; });
  const tPop = NAMES.map((_, i) => s3.start + .15 + i * Math.max(.15, (s3.end - s3.start - .3) / 6));
  /* panneaux d'étape (zone 630 → 1450) */
  const PZ = (i, css = '') => { const e = bx(root, 40, 640, 1000, 810, css); e.style.zIndex = 4; e.dataset.bleed = ''; return e; };
  // 1 — l'article réel
  const P1 = PZ(0, 'border-radius:28px;background:#fff;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.22)');
  const url = bx(P1, 20, 18, 960, 60, 'border-radius:30px;background:#F1F0F6;border:2px solid #E4E2EE'); ui(url, 'reflex-ia.com/blog/agents-code-ia-autonomes…', 26, 0, 900, 60, 'font:600 27px/1 var(--font);color:#3D3D52;white-space:nowrap');
  const pv = bx(P1, 0, 96, 1000, 714, 'overflow:hidden'), art = capture(pv, 'assets/shots/article.jpg', 0, 0, 1000, 1280, 6436, 'border-radius:0;box-shadow:none');
  const src = pastille(P1, 'Les chiffres viennent d\'ici', 250, 700, 500, GRN7, 32);
  // 2 — Claude Code : angle + 11 slides écrites
  const P2 = PZ(1, 'border-radius:28px;background:#16161E;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.3)');
  logoAt(P2, 'claude', 30, 24, 50); ui(P2, 'Claude Code', 96, 20, 500, 58, `font:700 34px/1 ${MONO7};color:#F0EEE6;white-space:nowrap`); bx(P2, 0, 96, 1000, 2, 'background:#2C2C3A');
  const L2 = (y, html, fs = 31) => ui(P2, html, 34, y, 940, 56, `font:600 ${fs}px/1.2 ${MONO7};color:#E6E6F0;white-space:pre`);
  const cmd = L2(124, ''), ang = L2(200, '<span style="color:#5BD68F">Angle</span>  déléguer le code, garder l\'idée'), txt = L2(270, '<span style="color:#5BD68F">Texte</span>  11 slides écrites');
  const bars = Array.from({ length: 11 }, (_, i) => { const r = bx(P2, 34 + (i % 2) * 470, 350 + Math.floor(i / 2) * 72, 440, 56, 'border-radius:12px;background:#23232F;border:2px solid #3A3A4C');
    ui(r, String(i + 1).padStart(2, '0'), 16, 0, 60, 56, `font:700 26px/1 ${MONO7};color:#9AD1FF`); bx(r, 80, 22, 180 + (i * 37) % 160, 12, 'border-radius:6px;background:#5A5A72'); return r; });
  // 3 — les modèles de Hari donnent le style
  const P3 = PZ(2, 'border-radius:28px;background:#fff;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.22)');
  const R1 = capture(P3, 'assets/refs/06-reunions-ia-slide-1-couverture.jpg', 40, 60, 380, 1080, 1350, 'transform:rotate(-4deg)'), R2 = capture(P3, 'assets/refs/07-reunions-ia-slide-2-trois-outils.jpg', 120, 260, 380, 1080, 1350, 'transform:rotate(5deg)');
  const arr = ui(P3, '→', 510, 300, 120, 140, 'justify-content:center;font:900 120px/1 var(--font);color:#6C5CE7'); const out3 = capture(P3, SL7(5, 1), 620, 130, 340, 1080, 1350);
  const lbM = pastille(P3, 'modèles', 120, 720, 300, VIO7, 32), lbS = pastille(P3, 'même style', 620, 720, 340, GRN7, 32);
  // 4 — chaque slide = une seule image générée
  const P4 = PZ(3, 'border-radius:28px;background:#fff;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.22)');
  const G4 = Array.from({ length: 11 }, (_, i) => { const g = bx(P4, 34 + (i % 4) * 236, 28 + Math.floor(i / 4) * 252, 220, 236, 'border-radius:10px;overflow:hidden;box-shadow:0 8px 20px rgba(20,15,50,.18)'); const im = img(g, SL7(5, i + 1)); im.style.cssText += ';width:100%;height:100%;object-fit:cover;object-position:top;display:block'; return g; });
  const cost = bx(P4, 690, 560, 280, 200, `border-radius:30px;background:${YE3};box-shadow:0 16px 40px rgba(0,0,0,.2)`); ui(cost, '≈ 0,05 €', 0, 22, 280, 80, 'justify-content:center;font:900 64px/1 var(--font);color:#0F1020;white-space:nowrap'); ui(cost, 'la slide', 0, 122, 280, 46, 'justify-content:center;font:800 34px/1 var(--font);color:#0F1020;white-space:nowrap');
  // 5 — relue slide par slide, refaite si faute
  const P5 = PZ(4, 'border-radius:28px;background:#fff;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.22)');
  const big5 = capture(P5, SL7(5, 2), 40, 40, 520, 1080, 1350); const lens = bx(P5, 120, 160, 200, 200, 'border-radius:50%;border:12px solid #0F1020;background:rgba(255,255,255,.12);box-shadow:0 10px 30px rgba(0,0,0,.3)'); lens.dataset.bleed = '';
  const CK = ['Texte', 'Chiffres', 'Logos'].map((n, i) => { const r = bx(P5, 600, 80 + i * 130, 360, 100, 'border-radius:24px;background:#F1F0F6'); ui(r, n, 30, 0, 220, 100, 'font:800 40px/1 var(--font);color:#0F1020;white-space:nowrap');
    const b = bx(r, 260, 18, 64, 64, `border-radius:50%;background:${GRN7}`); ui(b, '✓', 0, 0, 64, 64, 'justify-content:center;font:900 40px/1 var(--font);color:#fff'); return { r, b }; });
  const redo = bx(P5, 600, 480, 360, 110, `border-radius:55px;background:${RED7}`); const redoT = ui(redo, 'Faute → refaite', 0, 0, 360, 110, 'justify-content:center;font:900 38px/1 var(--font);color:#fff;white-space:nowrap');
  const gen = ui(P5, '11 slides · 16 générations', 600, 640, 380, 60, 'justify-content:center;font:800 30px/1 var(--font);color:#55566E;white-space:nowrap');
  // 6 — les vrais logos collés à la fin
  const P6 = PZ(5, 'border-radius:28px;background:#fff;overflow:hidden;box-shadow:0 30px 70px rgba(20,15,50,.22)');
  const SW = 600, SX = 200, SY = 30, SH = 750; const big6 = capture(P6, SL7(5, 1), SX, SY, SW, 1080, 1350);
  const HL = [.233, .5, .767].map(rx => halo(P6, SX + SW * (rx - .1), SY + SH * .37, SW * .2, SH * .135, YE3));
  const PAN = [P1, P2, P3, P4, P5, P6];
  /* curseur pixel jaune : clique l'étape dite */
  const ST_Y = 450, clicks = st.map((a, i) => ({ t: a + .05, x: 40 + cxs[i] + 20, y: ST_Y + 70 }));
  const cur = makeHand(root, handPath({ t: s3.start, x: 900, y: 1300 }, clicks, { t: m.end, x: 860, y: 1300 }), clicks.map(c => c.t));
  ev('whoosh', m.start, { dur: .5 }); tPop.forEach(a => ev('pop', a, { amp: .3 })); clicks.forEach(c => ev('tick', c.t, { f: 1500 }));
  ev('ding', wt(SS[1], 'chiffre'), { f: 1318 }); ev('tick', wt(SS[2], 'angle'), { f: 2600, amp: .3 }); G4.forEach((_, i) => ev('pop', st[3] + .3 + i * .2, { amp: .2 })); ev('ding', wt(SS[4], 'centimes'), { f: 1568 });
  ev('thump', wt(SS[5], 'faute'), { amp: .5 }); HL.forEach((_, i) => ev('ding', st[5] + .5 + i * .25, { f: 1318 + i * 200 }));
  return t => { hd(t); cur.upd(t);
    /* le schéma naît en grand au centre, puis monte en haut quand la 1re étape commence */
    const up = io(P(t, st[0] - .45, .45)); ST.style.transform = `translateY(${((1 - up) * 330).toFixed(1)}px) scale(${(1.12 - .12 * up).toFixed(3)})`; ST.style.opacity = cl(P(t, s3.start - .1, .3) * 3); ST.style.visibility = t < s3.start - .12 ? 'hidden' : 'visible';
    let cur_i = -1; st.forEach((a, i) => { if (t >= a) cur_i = i; });
    nodes.forEach(({ d, num, lb }, i) => { const p = P(t, tPop[i], .35); d.style.transform = `scale(${(.2 + .8 * eoBack(p)).toFixed(3)})`; d.style.opacity = cl(p * 3); lb.style.opacity = cl(p * 3);
      const on = i === cur_i, done = i < cur_i; d.style.background = on ? VIO7 : done ? GRN7 : '#F1F0F6'; d.style.borderColor = on ? '#4B3FC4' : done ? '#0B6E49' : '#E4E2EE';
      num.style.color = on || done ? '#fff' : '#8C8FA8'; num.textContent = done ? '✓' : String(i + 1); lb.style.color = on ? VIO7 : done ? GRN7 : '#8C8FA8';
      if (on) d.style.transform += ` scale(${(1 + .1 * Math.sin(Math.PI * P(t, st[i], .4))).toFixed(3)})`; });
    fill.style.transform = `scaleX(${cl(cur_i < 0 ? 0 : (cur_i + io(P(t, st[cur_i], .6)) * (cur_i < 5 ? 1 : 0)) / 5).toFixed(3)})`;
    /* panneaux : l'étape dite entre par la droite, la précédente sort à gauche */
    PAN.forEach((e, i) => { const a = st[i], b = i < 5 ? st[i + 1] : 1e9; const p = P(t, a, .45), q = P(t, b, .4);
      e.style.visibility = t < a - .02 || q >= 1 ? 'hidden' : 'visible'; e.style.opacity = cl(p * 2.5) * (1 - q);
      e.style.transform = `translateX(${((1 - eo(p)) * 300 - eo(q) * 300).toFixed(1)}px) scale(${(.94 + .06 * eo(p)).toFixed(3)})`; });
    // 1
    art.b.style.transform = `translateY(${(-lerp(0, 1100, io(P(t, st[0] + .2, st[1] - st[0])))).toFixed(1)}px)`; pastilleUpd(src, t, wt(SS[1], 'chiffre') - .05);
    // 2
    typeIn(cmd, '> Carrousel de : reflex-ia.com/blog/agents-code…', t, st[1] + .1, st[1] + .7);
    [[ang, wt(SS[2], 'angle')], [txt, wt(SS[2], 'crit')]].forEach(([e, a]) => app(e, t, a)); bars.forEach((r, i) => app(r, t, wt(SS[2], 'crit') + .1 + i * .09, 30));
    // 3
    app(R1.b, t, st[2] + .1); R1.b.style.transform += ' rotate(-4deg)'; app(R2.b, t, st[2] + .3); R2.b.style.transform += ' rotate(5deg)'; app(arr, t, st[2] + .45, 0); arr.style.transform += ` translateX(${(14 * Math.sin(t * 6)).toFixed(1)}px)`; app(out3.b, t, st[2] + .65);
    pastilleUpd(lbM, t, st[2] + .4); pastilleUpd(lbS, t, st[2] + .9);
    // 4
    G4.forEach((g, i) => { const a = st[3] + .3 + i * .2, p = P(t, a, .3); g.style.opacity = cl(p * 3); g.style.transform = `translateY(${((1 - eoBack(p)) * 60).toFixed(1)}px) scale(${(.85 + .15 * eoBack(p)).toFixed(3)})`; g.style.visibility = t < a - .02 ? 'hidden' : 'visible'; });
    pop7(cost, t, wt(SS[4], 'centimes') - .25, -5);
    // 5
    const lp = io(P(t, st[4] + .2, 2.2)); lens.style.transform = `translate(${(Math.sin(lp * 6.3) * 120 + 60).toFixed(1)}px,${(lp * 380).toFixed(1)}px)`;
    CK.forEach(({ r, b }, i) => { app(r, t, st[4] + .3 + i * .3, 0); const pb = P(t, st[4] + .5 + i * .3, .3); b.style.transform = `scale(${(eoBack(pb)).toFixed(3)})`; });
    pop7(redo, t, wt(SS[5], 'faute') - .1, -4); app(gen, t, wt(SS[5], 'refait'), 20);
    // 6
    HL.forEach((h, i) => haloUpd(h, t, st[5] + .5 + i * .25)); big6.b.style.transform = `scale(${(1 + .04 * io(P(t, st[5], 2))).toFixed(3)})`;
  };
});

/* ----- 4 — payoff : retour au vrai carrousel (même cadre que le hook = boucle), prêt à publier ; « comme celui-ci » : couverture + 0,82 € ----- */
scene('payoff', ['Prêt à publier', 'Comme celui-ci'], (root, m) => {
  const s = S(m, 's10'), tC = wt(s, 'comme');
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
scene('cta', ['Commente « carrousel »', 'Abonne-toi pour la suite'], (root, m) => {
  const s = S(m, 's11'), tS = wt(s, 'abonne');
  const hd = titres(root, [['Commente « ' + kc('carrousel', YE3) + ' »', s.start - .1], ['Abonne-toi pour la ' + kc('suite', YE3), tS - .1]]);
  const card = bx(root, 60, 620, 960, 260, 'border-radius:40px;background:#fff;box-shadow:0 24px 60px rgba(0,0,0,.4)'); card.style.zIndex = 5; card.dataset.bleed = '';
  bx(card, 40, 80, 100, 100, 'border-radius:50%;background:conic-gradient(#FEDA75,#FA7E1E,#D62976,#962FBF,#4F5BD5,#FEDA75)');
  const fld = bx(card, 170, 70, 560, 120, 'border-radius:60px;background:#F1F0F6;border:3px solid #E4E2EE');
  const ty = ui(fld, '', 40, 0, 500, 120, 'font:800 54px/1 var(--font);color:#0F1020;white-space:nowrap');
  const btn = ui(card, 'Publier', 750, 70, 180, 120, `justify-content:center;font:900 44px/1 var(--font);color:#0095F6;white-space:nowrap`);
  const sub = bx(root, 190, 990, 700, 150, 'border-radius:75px;background:#0095F6;box-shadow:0 20px 50px rgba(0,149,246,.45)'); sub.style.zIndex = 5; sub.dataset.bleed = '';
  const subT = ui(sub, "S'abonner", 0, 0, 700, 150, 'justify-content:center;font:900 62px/1 var(--font);color:#fff;white-space:nowrap');
  const tK = Math.min(tS - .1, s.start + .9), tB = Math.min(m.end - .5, tS + .55);
  const cur = makeHand(root, handPath({ t: s.start, x: 900, y: 1400 }, [{ t: tK, x: 840, y: 750 }, { t: tB, x: 600, y: 1070 }], { t: m.end, x: 640, y: 1110 }), [tK, tB]);
  ev('pop', s.start); ticks(s.start + .15, 8, 2400); ev('tick', tK, { f: 1500 }); ev('ding', tK + .1, { f: 1318 }); ev('whoosh', tS - .2, { dur: .45 }); ev('tick', tB, { f: 1500 }); ev('ding', tB + .1, { f: 1568 });
  return t => { hd(t); rise7(card, t, m.start, 80); cur.upd(t);
    typeIn(ty, 'carrousel', t, s.start + .1, s.start + .7); btn.style.color = t >= tK ? '#0F1020' : '#0095F6';
    rise7(sub, t, tS - .25, 80); const on = t >= tB; sub.style.background = on ? '#2A2B3D' : '#0095F6'; subT.textContent = on ? 'Abonné ✓' : "S'abonner";
    if (on) sub.style.transform += ` scale(${(1 + .06 * Math.sin(Math.PI * P(t, tB, .35))).toFixed(3)})`; };
});
