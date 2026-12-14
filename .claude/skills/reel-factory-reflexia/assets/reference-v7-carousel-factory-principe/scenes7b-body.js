/* ===== reel n°7b « Carousel Factory, le principe » (14/12/2026). Règles HOOKS_ET_STRUCTURES.md : ouverture 0,7 s, hook résultat d'abord dès 0,8 s (même hook que la v7),
   puis le PRINCIPE : séparer le fond (données) et la forme (charte + modèle) → une commande → changer la charte suffit → relecture slide par slide → boucle → CTA.
   Vrai : slides Reflex IA (carrousels n°4 et « Agent IA autonome »), Les Confits, EndoReconversion ; palettes, logos rognés, modèles réels (assets du n°7 v6/v7).
   Schéma / mise en scène : la maquette du modèle « Liste » recolorée (bascule de charte), la commande tapée à Claude, la publication Instagram et le commentaire. ===== */
const S7 = k => `assets/slides/${k}.jpg`, SW7 = 540, SH7 = 675;
const PAL7 = { rx: ['#FFD93B', '#6C5CE7', '#0F1020'], cf: ['#F2A03D', '#B3204D', '#4E2750'], co: ['#1F7A4F', '#BFE8D2', '#FAF4E8'] };
const VIO7 = '#6C5CE7', CF7 = '#B3204D', CO7 = '#1F7A4F', YE7 = '#FFE600';
const MONO7 = "'JetBrains Mono',ui-monospace,Menlo,Consolas,monospace";
ORIG.hook = ['#F1EFFD', 'rgba(108,92,231,.16)', 'rgba(255,214,0,.14)'];
ORIG.systeme = ['#F6F5FB', 'rgba(108,92,231,.10)', 'rgba(59,139,212,.08)'];
ORIG.commande = ['#F3F1EC', 'rgba(217,119,87,.14)', 'rgba(108,92,231,.08)'];
ORIG.payoff = ['#F1EFFD', 'rgba(108,92,231,.16)', 'rgba(255,214,0,.14)'];
const lab7 = (p, txt, x, y, w, col = '#0F1020', fs = 34) => ui(p, txt, x, y, w, 50, `font:900 ${fs}px/1 var(--font);color:${col};white-space:nowrap`);
function detail7(p, k, sx, sy, sw, sh, x, y, w) { const h = Math.round(w * sh / sw), b = bx(p, x, y, w, h, 'overflow:hidden;border-radius:10px;background:#fff;box-shadow:0 8px 20px rgba(20,15,50,.14)'); const i = img(b, S7(k)); const k2 = w / sw; i.style.cssText += `;position:absolute;left:${(-sx * k2).toFixed(1)}px;top:${(-sy * k2).toFixed(1)}px;width:${(SW7 * k2).toFixed(1)}px;height:${(SH7 * k2).toFixed(1)}px`; return b; }
const rise7 = (e, t, a, dy = 120) => { const p = P(t, a, .45); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${((1 - eoBack(p)) * dy).toFixed(1)}px) scale(${(.92 + .08 * eoBack(p)).toFixed(3)})`; e.style.visibility = p <= 0 ? 'hidden' : 'visible'; };
/* grande slide unique qui change de marque sur place (balayage de gauche à droite) : keys [[k, t]] */
function slideMorph(root, x, y, w, keys) {
  const h = Math.round(w * SH7 / SW7), wrap = bx(root, x, y, w, h, ''); wrap.dataset.bleed = ''; wrap.style.zIndex = 4; wrap.style.transformOrigin = '50% 22%';
  const L = keys.map(([k]) => capture(wrap, S7(k), 0, 0, w, SW7, SH7, 'border:6px solid #fff;box-shadow:0 30px 70px rgba(20,15,50,.30)'));
  const ed = bx(wrap, 0, 0, 10, h, `background:${YE7};box-shadow:0 0 30px ${YE7}`); ed.style.zIndex = 20;
  return { wrap, h, upd(t) { let edge = -1;
    L.forEach((c, i) => { const a = keys[i][1], p = i === 0 ? 1 : io(P(t, a, .42)); c.b.style.clipPath = `inset(0 0 0 ${((1 - p) * 100).toFixed(1)}%)`; c.b.style.zIndex = 2 + i; c.b.style.visibility = i > 0 && t < a ? 'hidden' : 'visible'; if (i > 0 && p > 0 && p < 1) edge = (1 - p) * w; });
    ed.style.opacity = edge >= 0 ? 1 : 0; ed.style.transform = `translateX(${(edge - 5).toFixed(1)}px)`; } };
}

/* ----- 0 — ouverture (0,7 s) : la couverture en calques ----- */
scene('intro', [], introCover);

/* ----- 1 — hook : la même place, la slide change de marque ; la caméra recule (grand zoom → plan large), puis les trois slides en éventail ----- */
scene('hook', ['Trois marques', 'Rien redessiné'], (root, m) => {
  const s0 = S(m, 's0'), s1 = S(m, 's1');
  const hd = titres(root, [['Trois ' + kc('marques'), m.start + .02], ['Rien ' + kc('redessiné', '#E5383B'), s1.start - .1]]);
  const tM = wt(s0, 'marques'), tS = wt(s0, 'système');
  const CLP = bx(root, 0, 445, 1080, 1010, 'overflow:hidden'); CLP.dataset.bleed = ''; CLP.style.zIndex = 4;
  const X = 190, Y = 30, W = 700, M = slideMorph(CLP, X, Y, W, [['ra01', m.start], ['f102', tM + .05], ['e01', tS - .05]]);
  const pal = [0, 1, 2].map(i => bx(root, 930, 520 + i * 170, 110, 150, 'border-radius:20px;border:4px solid #fff;box-shadow:0 10px 24px rgba(20,15,50,.18)'));
  /* éventail final : les trois vraies slides nettes côte à côte */
  const F = [['ra01', 60, -7], ['e01', 700, 7], ['f102', 380, 0]].map(([k, x, r]) => { const c = capture(root, S7(k), x, 640, 320, SW7, SH7, 'border:5px solid #fff'); c.b.style.zIndex = 6; c.r = r; return c; });
  const pen = bx(root, 430, 1120, 220, 220, 'border-radius:50%;background:#0F1020;box-shadow:0 20px 50px rgba(15,16,32,.35)'); pen.style.zIndex = 9; pen.dataset.bleed = '';
  pen.innerHTML = '<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M30 70l6-18 28-28 12 12-28 28z" fill="#FFE600"/><path d="M30 70l6-18 12 12z" fill="#fff"/><path d="M22 22l56 56" stroke="#E5383B" stroke-width="9" stroke-linecap="round"/></svg>';
  ev('thump', m.start + .05, { amp: .6 }); ev('whoosh', tM, { dur: .45 }); ev('whoosh', tS - .1, { dur: .45 }); ev('whoosh', s1.start, { dur: .55 }); ev('pop', wt(s1, 'rien') + .1, { amp: .5 }); ev('ding', wt(s1, 'redessin'), { f: 1318 });
  return t => { hd(t); M.upd(t);
    const z = 1.5 - .5 * io(P(t, m.start, tS + .3 - m.start)), out = io(P(t, s1.start - .1, .45));
    M.wrap.style.transform = `scale(${(z * (1 - .55 * out)).toFixed(4)}) translateY(${(-40 * (1 - io(P(t, m.start, 1.2)))).toFixed(1)}px)`; M.wrap.style.opacity = 1 - out;
    const cur = t < tM + .05 ? 'rx' : t < tS - .05 ? 'cf' : 'co'; pal.forEach((e, j) => { e.style.background = PAL7[cur][j]; e.style.opacity = (1 - out) * cl(P(t, m.start + .3, .3) * 3); });
    F.forEach((c, i) => { const p = P(t, s1.start + .05 + i * .1, .45); c.b.style.opacity = cl(p * 3); c.b.style.transform = `translateY(${((1 - eoBack(p)) * 160).toFixed(1)}px) rotate(${(c.r * eo(p)).toFixed(2)}deg)`; c.b.style.visibility = p <= 0 ? 'hidden' : 'visible'; });
    const pp = P(t, wt(s1, 'rien'), .4); pen.style.opacity = cl(pp * 3); pen.style.transform = `scale(${(.3 + .7 * eoBack(pp)).toFixed(3)}) rotate(${(6 * Math.sin(t * 4)).toFixed(1)}deg)`; pen.style.visibility = pp <= 0 ? 'hidden' : 'visible'; };
});


/* ----- 2 — le principe : la vraie slide « Trois accords » ; halo bleu sur le contenu (fond), halo violet sur le look (forme) ; puis les deux cartes « contenu » / « look » se séparent au-dessus ----- */
ORIG.principe = ['#F1EFFD', 'rgba(59,139,212,.12)', 'rgba(108,92,231,.14)']; ORIG.bascule = ['#F6F5FB', 'rgba(108,92,231,.14)', 'rgba(255,214,0,.12)']; ORIG.controle = ['#EAF7F1', 'rgba(25,169,116,.14)', 'rgba(59,139,212,.08)']; ORIG.bascule = ['#F6F5FB', 'rgba(108,92,231,.14)', 'rgba(255,214,0,.12)']; ORIG.controle = ['#EAF7F1', 'rgba(25,169,116,.14)', 'rgba(59,139,212,.08)'];
scene('principe', ['Le principe : fond ≠ forme', 'Contenu + look'], (root, m) => {
  const s2 = S(m, 's2'), s2b = S(m, 's2b'), tF = wt(s2, 'fond'), tM = wt(s2, 'forme'), tC = wt(s2b, 'contenu'), tL = wt(s2b, 'look');
  const hd = titres(root, [['Le principe : ' + kc('fond', '#3B8BD4') + '≠' + kc('forme', VIO7), s2.start - .1], [kc('Contenu', '#3B8BD4') + '+' + kc('look', VIO7), s2b.start - .1]]);
  const sl = bx(root, 250, 470, 580, 725, ''); sl.dataset.bleed = ''; sl.style.zIndex = 4; sl.style.transformOrigin = '50% 100%';
  capture(sl, S7('f102'), 0, 0, 580, SW7, SH7, 'border:6px solid #fff;box-shadow:0 30px 70px rgba(20,15,50,.30)');
  const k = 580 / SW7, hT = halo(sl, 30 * k, 60 * k, 480 * k, 360 * k, '#3B8BD4'), hF = halo(sl, 0, 0, 580, 725, VIO7);
  const tag = (txt, col, x, y) => { const e = ui(root, txt, x, y, 300, 84, `justify-content:center;border-radius:42px;background:${col};font:900 44px/1 var(--font);color:#fff;white-space:nowrap;box-shadow:0 14px 34px rgba(20,15,50,.25)`); e.style.zIndex = 8; return e; };
  const tgF = tag('Fond', '#3B8BD4', 40, 560), tgM = tag('Forme', VIO7, 740, 1060); [tgF, tgM].forEach(e => e.dataset.deco = '');
  /* les deux cartes : contenu (les vrais textes de la slide) / look (palette, police, logo rognés de la vraie slide) */
  const cA = carte(root, 40, 470, 480, 520), cB = carte(root, 560, 470, 480, 520); [cA, cB].forEach(c => { c.style.zIndex = 6; c.dataset.bleed = ''; c.dataset.deco = ''; });
  lab7(cA, 'Le contenu', 30, 24, 400, '#3B8BD4', 44); lab7(cB, 'Le look', 30, 24, 400, VIO7, 44);
  ['Trois accords', '1 · Figue et chèvre frais', '2 · Cerise noire et brebis', '3 · Abricot et comté'].forEach((s, i) => ui(cA, s, 30, 110 + i * 92, 430, 76, `font:${i ? 700 : 900} ${i ? 30 : 42}px/1.1 var(--font);color:#23233A;white-space:nowrap;border-bottom:2px solid #ECEAF3`));
  PAL7.cf.forEach((c, j) => bx(cB, 30 + j * 140, 110, 120, 120, `border-radius:20px;background:${c};border:3px solid #E4E2EE`));
  ui(cB, 'Aa', 30, 260, 200, 110, `font:700 96px/1 Georgia,serif;color:${CF7}`); detail7(cB, 'f102', 30, 30, 120, 26, 30, 400, 400);
  const plus = ui(root, '+', 490, 680, 100, 100, `justify-content:center;font:900 90px/1 var(--font);color:#0F1020`); plus.style.zIndex = 7; plus.dataset.deco = '';
  ev('whoosh', s2.start - .1, { dur: .45 }); ev('pop', tF + .1, { amp: .4 }); ev('pop', tM + .1, { amp: .4 }); ev('whoosh', s2b.start - .1, { dur: .5 }); ev('pop', tC, { amp: .4 }); ev('pop', tL, { amp: .4 });
  return t => { hd(t);
    const sp = P(t, s2.start - .2, .45), down = io(P(t, s2b.start - .15, .5));
    sl.style.opacity = cl(sp * 3); sl.style.transform = `translateY(${((1 - eoBack(sp)) * 140 + 330 * down).toFixed(1)}px) scale(${(1 - .45 * down).toFixed(4)})`;
    haloUpd(hT, t, tF, tM); haloUpd(hF, t, tM, s2b.start - .1); pastilleUpd(tgF, t, tF); pastilleUpd(tgM, t, tM);
    tgF.style.opacity = Math.min(+tgF.style.opacity || 0, 1 - down); tgM.style.opacity = Math.min(+tgM.style.opacity || 0, 1 - down);
    [[cA, tC, -1], [cB, tL, 1]].forEach(([c, a, d]) => { const p = P(t, a - .15, .45); c.style.opacity = cl(p * 3); c.style.visibility = p <= 0 ? 'hidden' : 'visible'; c.style.transform = `translateX(${((1 - eoBack(p)) * 500 * d).toFixed(1)}px) rotate(${(d * 1.5 * Math.sin(t * 1.3)).toFixed(2)}deg)`; });
    const pp = P(t, tL + .1, .4); plus.style.opacity = cl(pp * 3); plus.style.transform = `scale(${(.3 + .7 * eoBack(pp)).toFixed(3)})`; };
});

/* ----- 3 — les trois briques : une grande carte par brique (Données / Charte / Modèle), glissé de l'une à l'autre, halo sur chaque mot dit ----- */
scene('systeme', ['Fond : mes données', 'Forme : la charte', 'Puis le modèle'], (root, m) => {
  const s3 = S(m, 's3'), s4 = S(m, 's4'), s5 = S(m, 's5');
  const hd = titres(root, [[kc('Fond', '#3B8BD4') + ': mes données', s3.start - .1], [kc('Forme', VIO7) + ': la charte', s4.start - .1], ['Puis ' + kc('le modèle', '#19A974'), s5.start - .1]]);
  const C = [0, 1, 2].map(() => carte(root, 50, 470, 980, 960)); C.forEach(c => { c.style.zIndex = 5; c.dataset.bleed = ''; });
  const head = (c, txt, col) => { lab7(c, txt, 40, 30, 600, col, 56); bx(c, 40, 104, 900, 3, 'background:#ECEAF3'); };
  head(C[0], 'Données', '#3B8BD4'); head(C[1], 'Charte', VIO7); head(C[2], 'Modèle', '#19A974');
  const dT = bx(C[0], 40, 130, 900, 180, 'border-radius:18px;background:#F4F3F8'); lab7(dT, 'Texte', 24, 14, 300, '#6A6B80', 28); ui(dT, '« Dans une confiture, chaque ingrédient travaille. »', 24, 66, 840, 96, 'font:700 34px/1.25 Georgia,serif;color:#23233A;white-space:normal');
  const dP = bx(C[0], 40, 330, 900, 440, 'border-radius:18px;background:#F4F3F8'); lab7(dP, 'Photos', 24, 14, 300, '#6A6B80', 28);
  const ph = ['f201', 'f301', 'f401'].map((k, i) => capture(dP, S7(k), 40 + i * 290, 66, 270, SW7, SH7));
  const dA = bx(C[0], 40, 790, 900, 140, 'border-radius:18px;background:#F4F3F8'); lab7(dA, 'Angle', 24, 14, 300, '#6A6B80', 28); const ang = ui(dA, 'Bien choisir', 24, 58, 360, 66, `justify-content:center;border-radius:33px;background:${CF7};font:800 32px/1 var(--font);color:#fff;white-space:nowrap`);
  const cC = bx(C[1], 40, 130, 900, 330, 'border-radius:18px;background:#F4F3F8'); lab7(cC, 'Couleurs', 24, 14, 300, '#6A6B80', 28);
  [['Reflex IA', 'rx'], ['Confitures', 'cf'], ['Coaching', 'co']].forEach(([n, k], i) => { ui(cC, n, 24, 74 + i * 82, 240, 64, 'font:800 30px/1 var(--font);white-space:nowrap'); PAL7[k].forEach((c, j) => bx(cC, 300 + j * 150, 74 + i * 82, 130, 64, `border-radius:14px;background:${c};border:2px solid #E4E2EE`)); });
  const cF = bx(C[1], 40, 480, 900, 200, 'border-radius:18px;background:#F4F3F8'); lab7(cF, 'Police', 24, 14, 300, '#6A6B80', 28);
  ui(cF, 'Aa', 40, 70, 180, 110, 'font:900 96px/1 var(--font);color:#0F1020'); ui(cF, 'Aa', 260, 70, 180, 110, `font:700 96px/1 Georgia,serif;color:${CF7}`); ui(cF, 'Aa', 480, 70, 180, 110, `font:800 96px/1 var(--font);color:${CO7};letter-spacing:-.04em`);
  const cL = bx(C[1], 40, 700, 900, 230, 'border-radius:18px;background:#F4F3F8'); lab7(cL, 'Logo', 24, 14, 300, '#6A6B80', 28);
  const lg = [detail7(cL, 'ra01', 30, 18, 130, 34, 30, 80, 240), detail7(cL, 'f102', 30, 30, 120, 26, 310, 80, 240), detail7(cL, 'e01', 10, 10, 260, 40, 590, 80, 250)];
  const MOD = [['f102', 'Liste', 'liste'], ['f201', 'Pas à pas', 'fabrication'], ['f401', 'Coulisses', 'coulisses'], ['f501', 'Pédagogie', 'dagogie']];
  const mods = MOD.map(([k, n, w], i) => { const x = 36 + i * 228; const c = capture(C[2], S7(k), x, 170, 212, SW7, SH7); ui(C[2], n, x, 450, 212, 50, 'justify-content:center;font:900 32px/1 var(--font);white-space:nowrap'); return { c, a: wt(s5, w) - .1, x }; });
  const mh = mods.map(({ x }) => halo(C[2], x, 170, 212, 265, '#19A974'));
  const note = ui(C[2], 'La mise en page, sans le contenu ni les couleurs', 40, 560, 900, 80, 'justify-content:center;font:800 34px/1.2 var(--font);color:#6A6B80;white-space:nowrap');
  const tTx = wt(s3, 'texte') - .1, tPh = wt(s3, 'photos') - .1, tAn = wt(s3, 'angle') - .1, tCo = wt(s4, 'couleurs') - .1, tPo = wt(s4, 'police') - .1, tLo = wt(s4, 'logo') - .1;
  const hTx = halo(C[0], 40, 130, 900, 180, '#3B8BD4'), hPh = halo(C[0], 40, 330, 900, 440, '#3B8BD4'), hAn = halo(C[0], 40, 790, 900, 140, '#3B8BD4'), hCo = halo(C[1], 40, 130, 900, 330, VIO7), hPo = halo(C[1], 40, 480, 900, 200, VIO7), hLo = halo(C[1], 40, 700, 900, 230, VIO7);
  [s3, s4, s5].forEach(s => ev('whoosh', s.start - .15, { dur: .5 })); [tTx, tPh, tAn, tCo, tPo, tLo].forEach(a => ev('pop', a + .2, { amp: .25 })); mods.forEach(({ a }) => ev('pop', a + .1, { amp: .3 }));
  const T0 = [s3.start - .2, s4.start - .15, s5.start - .15];
  return t => { hd(t);
    C.forEach((c, i) => { const pin = i === 0 ? io(P(t, T0[0], .45)) : io(P(t, T0[i], .5)), pout = i < 2 ? io(P(t, T0[i + 1], .5)) : 0;
      c.style.visibility = pin <= 0 || pout >= 1 ? 'hidden' : 'visible'; c.style.opacity = cl(pin * 2.5);
      c.style.transform = `translateX(${((1 - pin) * 1100 - pout * 1100).toFixed(1)}px) rotate(${((1 - pin) * 4 - pout * 4).toFixed(2)}deg) scale(${(1 + .006 * Math.sin(t * 1.7)).toFixed(4)})`; });
    haloUpd(hTx, t, tTx, tPh); haloUpd(hPh, t, tPh, tAn); haloUpd(hAn, t, tAn, T0[1]); haloUpd(hCo, t, tCo, tPo); haloUpd(hPo, t, tPo, tLo); haloUpd(hLo, t, tLo, T0[2]);
    ph.forEach((p, i) => glisse(p.b, t, tPh + i * .12, 60, 0, .35)); pastilleUpd(ang, t, tAn + .1); lg.forEach((e, i) => glisse(e, t, tLo + i * .12, 0, 30, .35));
    mods.forEach(({ a, c }, i) => { haloUpd(mh[i], t, a, i < 3 ? mods[i + 1].a : m.end); c.b.style.transform = `scale(${(1 + .05 * Math.max(0, Math.sin(P(t, a, .5) * Math.PI))).toFixed(3)})`; });
    glisse(note, t, mods[3].a + .3, 0, 30, .4); };
});

/* ----- 4 — la commande : les trois briques convergent vers Claude (points qui circulent le long des liens), la commande s'écrit, puis les vraies slides Confits sortent ----- */
scene('commande', ['Claude assemble les trois', 'À la bonne charte'], (root, m) => {
  const s6 = S(m, 's6'), s7 = S(m, 's7'), tCmd = wt(s6, 'commande'), tSl = wt(s7, 'slides') - .1, tCh = wt(s7, 'charte') - .1;
  const hd = titres(root, [[kc('Claude', '#D97757') + 'assemble les trois', s6.start - .1], ['À la bonne ' + kc('charte', CF7), tCh]]);
  const hub = bx(root, 0, 0, 1080, 760, ''); hub.dataset.bleed = ''; place(hub, 0, 460, 1080, 760); hub.style.transformOrigin = '50% 0%'; hub.style.zIndex = 5;
  const COL = ['#3B8BD4', VIO7, '#19A974'], XS = [60, 390, 720];
  const IN = ['Données', 'Charte', 'Modèle'].map((n, i) => { const e = bx(hub, XS[i], 10, 300, 110, `border-radius:55px;background:${COL[i]};box-shadow:0 14px 34px rgba(20,15,50,.2)`); ui(e, n, 0, 0, 300, 110, 'justify-content:center;font:900 46px/1 var(--font);color:#fff'); return e; });
  const CX = 540, CY = 470;
  const DOTS = []; IN.forEach((_, i) => { const x0 = XS[i] + 150, y0 = 120;
    const len = Math.hypot(CX - x0, CY - 120 - y0), ang = Math.atan2(CY - 120 - y0, CX - x0) * 180 / Math.PI;
    const l = bx(hub, x0, y0, len, 6, `background:${COL[i]}55;border-radius:3px;transform-origin:0 50%;transform:rotate(${ang}deg)`); DOTS.push({ l, x0, y0, dx: CX - x0, dy: CY - 120 - y0, d: [0, 1, 2].map(() => bx(hub, 0, 0, 22, 22, `border-radius:50%;background:${COL[i]};box-shadow:0 0 14px ${COL[i]}`)) }); });
  const cl7 = bx(hub, CX - 150, CY - 150, 300, 300, 'border-radius:80px;background:#fff;box-shadow:0 30px 70px rgba(217,119,87,.35)'); logoAt(cl7, 'claude', 60, 40, 180); ui(cl7, 'Claude', 0, 230, 300, 50, 'justify-content:center;font:900 40px/1 var(--font);color:#0F1020');
  const Wn = bx(root, 50, 1080, 980, 250, 'border-radius:30px;background:#1E1D1A;box-shadow:0 30px 70px rgba(20,15,50,.35)'); Wn.style.zIndex = 6; Wn.dataset.bleed = '';
  const fld = bx(Wn, 24, 24, 932, 202, 'border-radius:22px;background:#2B2A26;border:3px solid #D97757');
  const cmd = ui(fld, '', 28, 0, 870, 202, `font:600 40px/1.3 ${MONO7};color:#F0EEE6;white-space:normal`);
  const FULL = 'Fais le carrousel : données Confits, charte Confits, modèle Liste';
  const OUT = ['f102', 'f201', 'f301'].map((k, i) => { const c = capture(root, S7(k), 70 + i * 320, 820, 300, SW7, SH7, 'border:5px solid #fff'); c.b.style.zIndex = 7; return c; });
  const pal = PAL7.cf.map((c, j) => { const e = bx(root, 300 + j * 170, 1230, 150, 90, `border-radius:20px;background:${c};border:4px solid #fff;box-shadow:0 10px 24px rgba(20,15,50,.2)`); e.style.zIndex = 7; return e; });
  const hl = halo(root, 70, 820, 940, 375, CF7); hl.style.zIndex = 8;
  const tT0 = s6.start + .45, tT1 = s6.end - .05, tEnter = tT1 + .1;
  const hand = makeHand(root, handPath({ t: s6.start, x: 980, y: 1400 }, [{ t: tEnter, x: 900, y: 1250 }], { t: m.end, x: 980, y: 1420 }), [tEnter]);
  ev('whoosh', s6.start - .15, { dur: .45 }); IN.forEach((_, i) => ev('pop', s6.start + .1 + i * .15, { amp: .3 })); ticks(tT0 + .1, 12, 2500); ev('pop', tEnter, { amp: .45 }); OUT.forEach((_, i) => ev('pop', tSl + .1 + i * .2, { amp: .4 })); ev('ding', tCh + .2, { f: 1568 });
  return t => { hd(t);
    const hp = P(t, s6.start - .15, .45), up = io(P(t, s7.start - .2, .5));
    hub.style.opacity = cl(hp * 3) * (1 - .85 * up); hub.style.transform = `scale(${(.92 + .08 * eoBack(hp) - .35 * up).toFixed(4)})`;
    IN.forEach((e, i) => { const p = P(t, s6.start + i * .15, .4); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${((1 - eoBack(p)) * -80).toFixed(1)}px)`; });
    DOTS.forEach(({ l, x0, y0, dx, dy, d }, i) => { const on = cl(P(t, s6.start + .3, .3) * 3); l.style.opacity = on; d.forEach((e, j) => { const f = ((t * .9 + j / 3 + i * .11) % 1); e.style.opacity = on * Math.sin(Math.PI * f); e.style.transform = `translate(${(x0 + dx * f - 11).toFixed(1)}px,${(y0 + dy * f - 11).toFixed(1)}px)`; }); });
    const pulse = Math.max(0, Math.sin(Math.PI * P(t, tCmd - .1, .5))); cl7.style.transform = `translateY(${(8 * Math.sin(t * 2.4)).toFixed(1)}px) scale(${(1 + .12 * pulse).toFixed(3)})`;
    const wp = P(t, tT0 - .3, .4), wo = io(P(t, tSl - .25, .35)); Wn.style.opacity = cl(wp * 3) * (1 - wo); Wn.style.transform = `translateY(${((1 - eoBack(wp)) * 120 + 60 * wo).toFixed(1)}px)`; Wn.style.visibility = wp <= 0 || wo >= 1 ? 'hidden' : 'visible';
    typeIn(cmd, FULL, t, tT0, tT1); if (t < tT1 + .3 && Math.floor(t * 3) % 2 === 0) cmd.textContent += '▍'; fld.style.borderColor = t >= tEnter ? '#19A974' : '#D97757';
    OUT.forEach((c, i) => { const p = P(t, tSl + .1 + i * .2, .45); c.b.style.opacity = cl(p * 3); c.b.style.transform = `translateY(${((1 - eoBack(p)) * -300).toFixed(1)}px) scale(${(.5 + .5 * eoBack(p)).toFixed(3)})`; c.b.style.visibility = p <= 0 ? 'hidden' : 'visible'; });
    pal.forEach((e, j) => rise7(e, t, tCh + j * .08, 60)); haloUpd(hl, t, tCh + .1); hand.upd(t); };
});

/* ----- 5 — la bascule : maquette du modèle « Liste » (schéma) ; seule la charte change (couleurs, police, logo rogné des vraies slides), la structure reste ----- */
const TH7 = {
  rx: { bg: '#F7F5FF', ink: '#0F1020', acc: '#6C5CE7', hl: '#FFD93B', font: "900 64px/1.05 var(--font)", logo: ['ra01', 30, 18, 130, 34], nom: 'Reflex IA' },
  cf: { bg: '#4E2750', ink: '#FFFFFF', acc: '#F2A03D', hl: '#B3204D', font: "700 66px/1.05 Georgia,serif", logo: ['f102', 30, 30, 120, 26], nom: 'Les Confits' },
  co: { bg: '#FAF4E8', ink: '#1F7A4F', acc: '#1F7A4F', hl: '#BFE8D2', font: "800 64px/1.05 var(--font)", logo: ['e01', 10, 10, 260, 40], nom: 'EndoReconversion' } };
function maquette7(p, th, x, y, w, h) {
  const b = bx(p, x, y, w, h, `border-radius:26px;overflow:hidden;background:${th.bg};border:6px solid #fff;box-shadow:0 30px 70px rgba(20,15,50,.30)`);
  const [k, sx, sy, sw, sh] = th.logo; detail7(b, k, sx, sy, sw, sh, 40, 36, 260);
  const tt = bx(b, 40, 150, w - 80, 170, `display:flex;align-items:center;font:${th.font};color:${th.ink};letter-spacing:-.02em`); tt.innerHTML = `<span><span style="background:${th.hl};padding:0 .12em;border-radius:.1em">Titre</span> du carrousel</span>`;   /* schéma : hors contrôle de texte (calques empilés du balayage) */
  [0, 1, 2].forEach(i => { const yy = 360 + i * 120; const nb = bx(b, 40, yy, 76, 76, `display:flex;align-items:center;justify-content:center;border-radius:50%;background:${th.acc};font:900 40px/1 var(--font);color:${th.bg}`); nb.textContent = String(i + 1);
    bx(b, 140, yy + 8, w - 220, 22, `border-radius:11px;background:${th.ink};opacity:.85`); bx(b, 140, yy + 46, w - 320, 16, `border-radius:8px;background:${th.ink};opacity:.35`); });
  return b; }
scene('bascule', ['Seule la charte change', 'Même modèle'], (root, m) => {
  const s8 = S(m, 's8'), s9 = S(m, 's9'), tMa = wt(s8, 'marque'), tCh = wt(s8, 'charte'), tMo = wt(s9, 'modèle'), tFo = wt(s9, 'forme');
  const hd = titres(root, [['Seule la ' + kc('charte', VIO7) + 'change', s8.start - .1], [kc('Même modèle', '#19A974'), s9.start - .1]]);
  const X = 140, Y = 560, W = 700, H = 760;
  const wrap = bx(root, X, Y, W, H, ''); wrap.dataset.bleed = ''; wrap.style.zIndex = 4;
  const keys = [['rx', s8.start - 1], ['cf', tMa], ['co', tCh], ['rx', tFo]];
  const L = keys.map(([k]) => maquette7(wrap, TH7[k], 0, 0, W, H));
  const ed = bx(wrap, 0, 0, 10, H, `background:${YE7};box-shadow:0 0 30px ${YE7}`); ed.style.zIndex = 20;
  const pal = [0, 1, 2].map(i => bx(root, 880, 600 + i * 170, 140, 150, 'border-radius:22px;border:4px solid #fff;box-shadow:0 10px 24px rgba(20,15,50,.18)'));
  const nom = ui(root, '', 140, 1340, 700, 90, 'justify-content:center;border-radius:45px;background:#0F1020;font:900 42px/1 var(--font);color:#fff;white-space:nowrap'); nom.style.zIndex = 6; nom.dataset.deco = '';
  const mod = ui(root, 'Modèle : Liste', 140, 470, 400, 70, `justify-content:center;border-radius:35px;background:#19A974;font:900 36px/1 var(--font);color:#fff;white-space:nowrap`); mod.style.zIndex = 6; mod.dataset.deco = '';
  const hS = halo(wrap, 30, 350, W - 60, 360, '#19A974'), hP = halo(root, 880, 600, 140, 490, VIO7);
  keys.slice(1).forEach(([, a]) => ev('whoosh', a - .05, { dur: .45 })); ev('pop', tMo, { amp: .4 }); ev('ding', tFo + .2, { f: 1318 });
  return t => { hd(t); let edge = -1, cur = 'rx';
    const p0 = P(t, s8.start - .2, .45); wrap.style.opacity = cl(p0 * 3); wrap.style.transform = `translateY(${((1 - eoBack(p0)) * 140).toFixed(1)}px)`;
    L.forEach((c, i) => { const a = keys[i][1], p = i === 0 ? 1 : io(P(t, a, .42)); c.style.clipPath = `inset(0 0 0 ${((1 - p) * 100).toFixed(1)}%)`; c.style.zIndex = 2 + i; c.style.visibility = i > 0 && t < a ? 'hidden' : 'visible'; if (p > .5) cur = keys[i][0]; if (i > 0 && p > 0 && p < 1) edge = (1 - p) * W; });
    ed.style.opacity = edge >= 0 ? 1 : 0; ed.style.transform = `translateX(${(edge - 5).toFixed(1)}px)`;
    pal.forEach((e, j) => { e.style.background = PAL7[cur][j]; rise7(e, t, s8.start + j * .08, 60); });
    nom.innerHTML = 'Charte : <span style="color:#FFE600;margin-left:.3em">' + TH7[cur].nom + '</span>'; rise7(nom, t, s8.start + .1, 60); rise7(mod, t, s8.start, 40);
    haloUpd(hS, t, tMo - .1, tFo - .1); haloUpd(hP, t, tFo - .1); };
});

/* ----- 6 — la relecture : les 11 vraies slides d'un carrousel Reflex IA cochées une par une, puis gros plan : titre, chiffres (pagination), logo ----- */
scene('controle', ['Je relis chaque slide', 'Titre · chiffres · logo'], (root, m) => {
  const s10 = S(m, 's10'), s10b = S(m, 's10b'), tTi = wt(s10b, 'titre'), tCi = wt(s10b, 'chiffres'), tLo = wt(s10b, 'logo'), tV = wt(s10b, 'vérifié');
  const hd = titres(root, [['Je relis ' + kc('chaque slide', '#19A974'), s10.start - .1], [kc('Titre', '#3B8BD4') + '·' + kc('chiffres', VIO7) + '·' + kc('logo', '#D97757'), s10b.start - .1]]);
  const grid = bx(root, 0, 0, 1080, 960, ''); grid.dataset.bleed = ''; place(grid, 0, 460, 1080, 960); grid.style.transformOrigin = '137px 140px';
  const KS = ['ra01', 'ra02', 'ra03', 'ra04', 'ra05', 'ra06', 'ra07', 'ra08', 'ra09', 'ra10', 'ra11'];
  const G = KS.map((k, i) => { const x = 40 + (i % 4) * 255, y = 10 + Math.floor(i / 4) * 310; const c = capture(grid, S7(k), x, y, 235, SW7, SH7, 'border:4px solid #fff');
    const ok = ui(grid, '✓', x + 170, y + 220, 76, 76, 'justify-content:center;border-radius:50%;background:#19A974;font:900 46px/1 var(--font);color:#fff;box-shadow:0 8px 20px rgba(25,169,116,.45)'); ok.style.zIndex = 3; return { c, ok, x, y }; });
  const tk = KS.map((_, i) => s10.start + .25 + i * Math.min(.21, (s10.end - s10.start - .3) / 11));
  const loupe = bx(grid, 0, 0, 150, 150, 'border-radius:50%;border:10px solid #0F1020;background:rgba(255,255,255,.18);box-shadow:0 10px 30px rgba(15,16,32,.35)'); loupe.style.zIndex = 4;
  const BW = 680, k = BW / SW7, big = bx(root, 200, 480, BW, Math.round(SH7 * k), ''); big.dataset.bleed = ''; big.style.zIndex = 6;
  capture(big, S7('ra01'), 0, 0, BW, SW7, SH7, 'border:6px solid #fff;box-shadow:0 30px 70px rgba(20,15,50,.30)');
  const hTi = halo(big, 26 * k, 60 * k, 470 * k, 120 * k, '#3B8BD4'), hCi = halo(big, 465 * k, 14 * k, 60 * k, 34 * k, VIO7), hLo = halo(big, 22 * k, 14 * k, 140 * k, 40 * k, '#D97757');
  const stamp = ui(root, 'Vérifié ✓', 330, 1250, 420, 110, 'justify-content:center;border-radius:28px;background:#19A974;font:900 56px/1 var(--font);color:#fff;white-space:nowrap;box-shadow:0 18px 40px rgba(25,169,116,.45)'); stamp.style.zIndex = 9; stamp.dataset.deco = '';
  tk.forEach((a, i) => ev('pop', a + .1, { amp: .22 + .02 * (i % 3) })); ev('whoosh', s10b.start - .15, { dur: .5 }); [tTi, tCi, tLo].forEach(a => ev('pop', a, { amp: .4 })); ev('ding', tV + .1, { f: 1568 });
  return t => { hd(t);
    const gp = P(t, s10.start - .2, .45), go = io(P(t, s10b.start - .2, .45)); grid.style.opacity = cl(gp * 3) * (1 - go); grid.style.transform = `scale(${(.94 + .06 * eoBack(gp) + 1.2 * go).toFixed(4)})`; grid.style.visibility = go >= 1 ? 'hidden' : 'visible';
    G.forEach(({ ok }, i) => { const p = P(t, tk[i], .3); ok.style.opacity = cl(p * 3); ok.style.transform = `scale(${(.2 + .8 * eoBack(p)).toFixed(3)})`; ok.style.visibility = p <= 0 ? 'hidden' : 'visible'; });
    let j = 0; while (j < 10 && t > tk[j + 1]) j++; const f = cl((t - tk[j]) / .21), nx = G[Math.min(10, j + 1)], cx = G[j].x + (nx.x - G[j].x) * (j < 10 ? eo(f) : 0), cy = G[j].y + (nx.y - G[j].y) * (j < 10 ? eo(f) : 0);
    loupe.style.transform = `translate(${(cx + 42).toFixed(1)}px,${(cy + 70).toFixed(1)}px)`; loupe.style.opacity = t < tk[0] - .2 || t > tk[10] + .4 ? 0 : 1;
    const bp = P(t, s10b.start - .1, .45); big.style.opacity = cl(bp * 3); big.style.visibility = bp <= 0 ? 'hidden' : 'visible'; big.style.transform = `scale(${(.6 + .4 * eoBack(bp)).toFixed(3)})`;
    haloUpd(hTi, t, tTi - .1, tCi - .1); haloUpd(hCi, t, tCi - .1, tLo - .1); haloUpd(hLo, t, tLo - .1, tV); pastilleUpd(stamp, t, tV); };
});

/* ----- 4 — payoff (boucle) : retour à la slide du hook ; la charte change encore, puis on revient au plan serré du début ----- */
scene('payoff', ['Tu changes la charte', 'Le système fait le reste'], (root, m) => {
  const s8 = S(m, 's11'), tC = wt(s8, 'charte'), tR = wt(s8, 'système');
  const hd = titres(root, [['Tu changes la ' + kc('charte'), s8.start - .1], ['Le système fait ' + kc('le reste', '#19A974'), tR - .1]]);
  const CLP = bx(root, 0, 445, 1080, 1010, 'overflow:hidden'); CLP.dataset.bleed = ''; CLP.style.zIndex = 4;
  const M = slideMorph(CLP, 190, 30, 700, [['f102', m.start - 1], ['e01', tC - .2], ['ra01', tR + .1]]);
  const pal = [0, 1, 2].map(i => bx(root, 930, 520 + i * 170, 110, 150, 'border-radius:20px;border:4px solid #fff;box-shadow:0 10px 24px rgba(20,15,50,.18)'));
  ev('whoosh', tC - .25, { dur: .45 }); ev('whoosh', tR + .05, { dur: .45 }); ev('thump', m.end - .3, { amp: .5 });
  return t => { hd(t); M.upd(t);
    const zin = io(P(t, tR + .3, m.end - tR - .3)); rise7(M.wrap, t, m.start - .2, 90); M.wrap.style.transform += ` scale(${(1 + .5 * zin).toFixed(4)})`;
    const cur = t < tC - .2 ? 'cf' : t < tR + .1 ? 'co' : 'rx'; pal.forEach((e, j) => { e.style.background = PAL7[cur][j]; e.style.opacity = 1 - zin; }); };
});


/* ----- 5 — appel : commenter « carrousel » sous la publication (curseur pixel jaune : clic dans le champ, puis Publier) ----- */
scene('cta', ['Commente « carrousel »'], (root, m) => {
  const s9 = S(m, 's12'), tC = s9.start + .15, tT0 = tC + .25, tT1 = tT0 + .8, tP = tT1 + .3;
  const hd = titres(root, [['Commente ' + kc('« carrousel »', YE7), s9.start - .1]]);
  const post = carte(root, 90, 450, 900, 1060); post.style.zIndex = 5; post.dataset.bleed = '';
  bx(post, 30, 22, 60, 60, 'border-radius:50%;background:conic-gradient(#FEDA75,#FA7E1E,#D62976,#962FBF,#4F5BD5,#FEDA75)'); ui(post, 'reflexia', 108, 22, 300, 60, 'font:800 32px/1 var(--font);white-space:nowrap'); logoAt(post, 'instagram', 800, 26, 52);
  capture(post, S7('ra01'), 150, 100, 600, SW7, SH7);
  const field = bx(post, 30, 950, 840, 90, 'border-radius:24px;border:2px solid #DBDBDB;background:#FAFAFA'), inp = ui(field, '', 28, 0, 540, 90, 'font:500 38px/1 var(--font);color:#262626;white-space:nowrap');
  const phd = ui(field, 'Ajouter un commentaire…', 28, 0, 560, 90, 'font:500 34px/1 var(--font);color:#8E8E8E;white-space:nowrap'), pub = ui(field, 'Publier', 650, 0, 170, 90, 'justify-content:center;font:800 34px/1 var(--font);color:#0095F6;white-space:nowrap');
  const cm = bx(post, 30, 860, 840, 80); bx(cm, 0, 12, 56, 56, 'border-radius:50%;background:#C7C7CC'); ui(cm, '<b>toi</b>&nbsp; carrousel', 76, 0, 600, 80, 'font:500 36px/1 var(--font);white-space:nowrap');
  const FY = 450 + 950 + 45;
  const hand = makeHand(root, handPath({ t: m.start, x: 760, y: 1000 }, [{ t: tC, x: 340, y: FY }, { t: tP, x: 830, y: FY }], { t: m.end, x: 760, y: 1300 }), [tC, tP]);
  ev('whoosh', m.start, { dur: .4 }); ev('pop', tC, { amp: .35 }); ticks(tT0, 9, 2500); ev('pop', tP, { amp: .45 }); ev('ding', tP + .15, { f: 1568 });
  return t => { hd(t); rise7(post, t, m.start - .1, 100); typeIn(inp, 'carrousel', t, tT0, tT1); phd.style.opacity = t < tT0 ? 1 : 0; inp.style.opacity = t < tP ? 1 : 0; field.style.borderColor = t >= tC && t < tP ? '#0095F6' : '#DBDBDB';
    pub.style.opacity = t >= tT0 && t < tP ? 1 : .35; glisse(cm, t, tP + .05, 0, 40); hand.upd(t); };
});
