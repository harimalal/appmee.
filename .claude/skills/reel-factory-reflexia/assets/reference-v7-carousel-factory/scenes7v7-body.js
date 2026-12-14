/* ===== reel n°7 v7 « Carousel Factory » (14/12/2026). Règles HOOKS_ET_STRUCTURES.md : ouverture 0,7 s, hook résultat d'abord dès 0,8 s
   (la vraie slide change de marque sur place, grand recul de caméra collé à la phrase), structure S7 système, boucle, CTA court.
   Vrai : slides Reflex IA (carrousel n°4), Les Confits, EndoReconversion ; palettes, logos rognés, modèles réels (assets du n°7 v6).
   Mise en scène : la commande tapée à Claude, la publication Instagram et le commentaire. ===== */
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

/* ----- 2 — le système : Claude au centre, trois entrées ; puis une grande carte par entrée, qui remplace la précédente (glissé), halo sur ce qui est dit ----- */
scene('systeme', ['Trois choses à Claude', 'Mes données', 'Ma charte', 'Un modèle'], (root, m) => {
  const s2 = S(m, 's2'), s3 = S(m, 's3'), s4 = S(m, 's4'), s5 = S(m, 's5');
  const hd = titres(root, [['Trois choses à ' + kc('Claude', '#D97757'), s2.start - .1], [kc('Mes données', '#3B8BD4'), s3.start - .1], [kc('Ma charte', VIO7), s4.start - .1], [kc('Un modèle', '#19A974'), s5.start - .1]]);
  /* Claude au centre, trois entrées qui s'allument */
  const hub = bx(root, 0, 0, 1080, 1000, ''); hub.dataset.bleed = ''; place(hub, 0, 450, 1080, 1000);
  const cl7 = bx(hub, 390, 120, 300, 300, 'border-radius:80px;background:#fff;box-shadow:0 30px 70px rgba(217,119,87,.35)'); logoAt(cl7, 'claude', 60, 40, 180); ui(cl7, 'Claude', 0, 230, 300, 50, 'justify-content:center;font:900 40px/1 var(--font);color:#0F1020');
  const IN = [['Données', '#3B8BD4', 60], ['Charte', VIO7, 390], ['Modèle', '#19A974', 720]].map(([n, c, x]) => { const e = bx(hub, x, 620, 300, 120, `border-radius:60px;background:${c};box-shadow:0 14px 34px rgba(20,15,50,.2)`); ui(e, n, 0, 0, 300, 120, 'justify-content:center;font:900 48px/1 var(--font);color:#fff'); return e; });
  const lines = IN.map((_, i) => bx(hub, [210, 540, 870][i] - 4, 430, 8, 190, `background:linear-gradient(${['#3B8BD4', VIO7, '#19A974'][i]},transparent);border-radius:4px`));
  /* cartes */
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
  const MOD = [['f102', 'Liste', 'liste'], ['f401', 'Coulisses', 'coulisses'], ['f501', 'Pédagogie', 'dagogie']];
  const mods = MOD.map(([k, n, w], i) => { const c = capture(C[2], S7(k), 40 + i * 305, 150, 290, SW7, SH7); ui(C[2], n, 40 + i * 305, 530, 290, 50, 'justify-content:center;font:900 38px/1 var(--font);white-space:nowrap'); return { c, a: wt(s5, w) - .1, x: 40 + i * 305 }; });
  const mh = mods.map(({ x }) => halo(C[2], x, 150, 290, 363, '#19A974'));
  const tTx = wt(s3, 'texte') - .1, tPh = wt(s3, 'photos') - .1, tAn = wt(s3, 'angle') - .1, tCo = wt(s4, 'couleurs') - .1, tPo = wt(s4, 'police') - .1, tLo = wt(s4, 'logo') - .1;
  const hTx = halo(C[0], 40, 130, 900, 180, '#3B8BD4'), hPh = halo(C[0], 40, 330, 900, 440, '#3B8BD4'), hAn = halo(C[0], 40, 790, 900, 140, '#3B8BD4'), hCo = halo(C[1], 40, 130, 900, 330, VIO7), hPo = halo(C[1], 40, 480, 900, 200, VIO7), hLo = halo(C[1], 40, 700, 900, 230, VIO7);
  const tIn = [wt(s2, 'trois'), wt(s2, 'choses'), wt(s2, 'claude')];
  ev('pop', s2.start, { amp: .4 }); tIn.forEach((a, i) => ev('pop', a + .1 + i * .05, { amp: .3 })); [s3, s4, s5].forEach(s => ev('whoosh', s.start - .15, { dur: .5 })); [tTx, tPh, tAn, tCo, tPo, tLo].forEach(a => ev('pop', a + .2, { amp: .25 })); mods.forEach(({ a }) => ev('pop', a + .1, { amp: .3 }));
  const T0 = [s3.start - .15, s4.start - .15, s5.start - .15];
  return t => { hd(t);
    const hp = P(t, s2.start - .1, .45), ho = io(P(t, T0[0], .45)); hub.style.opacity = cl(hp * 3) * (1 - ho); hub.style.transform = `scale(${(.9 + .1 * eoBack(hp) - .1 * ho).toFixed(3)})`; hub.style.visibility = hp <= 0 || ho >= 1 ? 'hidden' : 'visible';
    cl7.style.transform = `translateY(${(8 * Math.sin(t * 2.4)).toFixed(1)}px)`;
    IN.forEach((e, i) => { const p = P(t, s2.start + .2 + i * .25, .4); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${((1 - eoBack(p)) * 80).toFixed(1)}px)`; lines[i].style.opacity = cl(p * 2); });
    C.forEach((c, i) => { const pin = io(P(t, T0[i], .5)), pout = i < 2 ? io(P(t, T0[i + 1], .5)) : 0;
      c.style.visibility = pin <= 0 || pout >= 1 ? 'hidden' : 'visible'; c.style.opacity = cl(pin * 2.5);
      c.style.transform = `translateX(${((1 - pin) * 1100 - pout * 1100).toFixed(1)}px) rotate(${((1 - pin) * 4 - pout * 4).toFixed(2)}deg) scale(${(1 + .006 * Math.sin(t * 1.7)).toFixed(4)})`; });
    haloUpd(hTx, t, tTx, tPh); haloUpd(hPh, t, tPh, tAn); haloUpd(hAn, t, tAn, T0[1]); haloUpd(hCo, t, tCo, tPo); haloUpd(hPo, t, tPo, tLo); haloUpd(hLo, t, tLo, T0[2]);
    ph.forEach((p, i) => glisse(p.b, t, tPh + i * .12, 60, 0, .35)); pastilleUpd(ang, t, tAn + .1); lg.forEach((e, i) => glisse(e, t, tLo + i * .12, 0, 30, .35));
    mods.forEach(({ a, c }, i) => { haloUpd(mh[i], t, a, i < 2 ? mods[i + 1].a : m.end); c.b.style.transform = `scale(${(1 + .05 * Math.max(0, Math.sin(P(t, a, .5) * Math.PI))).toFixed(3)})`; }); };
});

/* ----- 3 — une seule commande : gros plan sur le champ de Claude (la commande s'écrit), recul, les vraies slides Confits sortent à leur charte ----- */
scene('commande', ['Une seule commande', 'À la bonne charte'], (root, m) => {
  const s6 = S(m, 's6'), tSl = wt(s6, 'slides') - .1, tCh = wt(s6, 'charte') - .1;
  const hd = titres(root, [['Une seule ' + kc('commande', '#D97757'), s6.start - .1], ['À la bonne ' + kc('charte', CF7), tCh]]);
  const Wn = bx(root, 50, 470, 980, 330, 'border-radius:30px;background:#1E1D1A;box-shadow:0 30px 70px rgba(20,15,50,.35)'); Wn.style.zIndex = 6; Wn.dataset.bleed = ''; Wn.style.transformOrigin = '50% 70%';
  logoAt(Wn, 'claude', 34, 28, 56); ui(Wn, 'Claude', 104, 26, 400, 60, 'font:800 38px/1 var(--font);color:#F0EEE6;white-space:nowrap');
  const fld = bx(Wn, 30, 110, 920, 190, 'border-radius:22px;background:#2B2A26;border:3px solid #D97757');
  const cmd = ui(fld, '', 28, 0, 860, 190, `font:600 40px/1.3 ${MONO7};color:#F0EEE6;white-space:normal`);
  const OUT = ['f102', 'f201', 'f301'].map((k, i) => { const c = capture(root, S7(k), 70 + i * 320, 880, 300, SW7, SH7, 'border:5px solid #fff'); c.b.style.zIndex = 5; return c; });
  const pal = PAL7.cf.map((c, j) => { const e = bx(root, 300 + j * 170, 1290, 150, 90, `border-radius:20px;background:${c};border:4px solid #fff;box-shadow:0 10px 24px rgba(20,15,50,.2)`); e.style.zIndex = 6; return e; });
  const hl = halo(root, 70, 880, 940, 375, CF7); hl.style.zIndex = 7;
  const FULL = 'Fais le carrousel : nouvelles données, charte Confits, modèle Liste';
  const tT0 = s6.start + .1, tT1 = tSl - .25, tEnter = tT1 + .1;
  const hand = makeHand(root, handPath({ t: s6.start - .2, x: 980, y: 1300 }, [{ t: tEnter, x: 880, y: 720 }], { t: m.end, x: 960, y: 820 }), [tEnter]);
  ev('whoosh', s6.start - .15, { dur: .45 }); ticks(tT0 + .1, 12, 2500); ev('pop', tEnter, { amp: .45 }); OUT.forEach((_, i) => ev('pop', tSl + .1 + i * .2, { amp: .4 })); ev('ding', tCh + .2, { f: 1568 });
  return t => { hd(t); rise7(Wn, t, s6.start - .2, 80);
    const z = 1.1 - .1 * io(P(t, tT1, .5)); Wn.style.transform += ` scale(${z.toFixed(4)})`;
    typeIn(cmd, FULL, t, tT0, tT1); if (t < tT1 + .3 && Math.floor(t * 3) % 2 === 0) cmd.textContent += '▍';
    fld.style.borderColor = t >= tEnter ? '#19A974' : '#D97757';
    OUT.forEach((c, i) => { const p = P(t, tSl + .1 + i * .2, .45); c.b.style.opacity = cl(p * 3); c.b.style.transform = `translateY(${((1 - eoBack(p)) * -260).toFixed(1)}px) scale(${(.6 + .4 * eoBack(p)).toFixed(3)})`; c.b.style.visibility = p <= 0 ? 'hidden' : 'visible'; });
    pal.forEach((e, j) => rise7(e, t, tCh + j * .08, 60)); haloUpd(hl, t, tCh + .1); hand.upd(t); };
});

/* ----- 4 — payoff (boucle) : retour à la slide du hook ; la charte change encore, puis on revient au plan serré du début ----- */
scene('payoff', ['Tu changes la charte', 'Le système fait le reste'], (root, m) => {
  const s8 = S(m, 's8'), tC = wt(s8, 'charte'), tR = wt(s8, 'système');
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
  const s9 = S(m, 's9'), tC = s9.start + .15, tT0 = tC + .25, tT1 = tT0 + .8, tP = tT1 + .3;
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
