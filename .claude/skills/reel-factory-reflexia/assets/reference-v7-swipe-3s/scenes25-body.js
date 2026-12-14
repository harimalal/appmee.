/* ===== reel n°25 « Pourquoi tes reels sont swipés en 3 s » (14/12/2026).
   Règles HOOKS_ET_STRUCTURES.md : ouverture 1 s max, hook visuel dès 1 s (grande courbe qui s'effondre + zoom collé à la phrase),
   une forme de courbe par erreur, payoff = courbe qui reste haute puis retour à l'image du hook (boucle), CTA court.
   Courbes : nos propres dessins (illustrations), aucune donnée chiffrée inventée. ===== */
const YE = '#FFE600', R25 = '#E5383B', G25 = '#0E8F5F', VI25 = '#6C5CE7';
ORIG.hook = ['#F1EFFD', 'rgba(108,92,231,.16)', 'rgba(255,214,0,.14)'];
['e1', 'e2', 'e3'].forEach(k => ORIG[k] = ['#FBF0EE', 'rgba(229,56,59,.13)', 'rgba(108,92,231,.10)']);
ORIG.payoff = ['#EAF7F1', 'rgba(14,143,95,.15)', 'rgba(255,214,0,.12)'];
const svgNS25 = 'http://www.w3.org/2000/svg';
const sEl = (par, tag, at) => { const e = document.createElementNS(svgNS25, tag); Object.entries(at).forEach(([k, v]) => e.setAttribute(k, v)); par.appendChild(e); return e; };

/* panneau « courbe de rétention » (dessin maison) : f(u) = part qui regarde encore, u = 0 → 1 sur 0:00 → 0:35 */
function courbe(p, x, y, w, f, opt = {}) {
  const h = Math.round(w * 460 / 700), k = w / 700, X0 = 110, X1 = 670, Y0 = 56, Y1 = 356;
  const wrap = bx(p, x, y, w, h, ''); wrap.dataset.bleed = ''; wrap.style.zIndex = 4; wrap.style.transformOrigin = '0 0';
  const pan = bx(wrap, 0, 0, w, h, 'border-radius:' + Math.round(36 * k) + 'px;background:#11131F;border:3px solid rgba(255,255,255,.12);box-shadow:0 30px 70px rgba(15,16,32,.40)'); pan.dataset.bleed = '';
  const svg = document.createElementNS(svgNS25, 'svg'); svg.setAttribute('viewBox', '0 0 700 460'); svg.setAttribute('width', w); svg.setAttribute('height', h); svg.style.cssText = 'position:absolute;left:0;top:0;overflow:visible'; pan.appendChild(svg);
  const lab = (s, xx, yy) => { const e = sEl(svg, 'text', { x: xx, y: yy, 'font-family': 'Inter,Arial', 'font-weight': 700, 'font-size': 24, fill: 'rgba(255,255,255,.55)' }); e.textContent = s; };
  lab('100 %', 22, 64); lab('50 %', 34, 214); lab('0', 70, 364); lab('0:00', 96, 420); lab('0:35', 600, 420);
  [Y0, (Y0 + Y1) / 2].forEach(yy => sEl(svg, 'line', { x1: X0, y1: yy, x2: X1, y2: yy, stroke: 'rgba(255,255,255,.16)', 'stroke-width': 2, 'stroke-dasharray': '8 10' }));
  sEl(svg, 'line', { x1: X0, y1: Y1, x2: X1, y2: Y1, stroke: 'rgba(255,255,255,.3)', 'stroke-width': 3 });
  const col = opt.col || YE;
  const ar = sEl(svg, 'path', { fill: col === YE ? 'rgba(255,230,0,.13)' : 'rgba(94,230,168,.14)' });
  const ln = sEl(svg, 'path', { fill: 'none', stroke: col, 'stroke-width': 9, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }); ln.style.filter = `drop-shadow(0 0 10px ${col === YE ? 'rgba(255,230,0,.8)' : 'rgba(94,230,168,.8)'})`;
  const dot = sEl(svg, 'circle', { r: 13, fill: '#11131F', stroke: col, 'stroke-width': 6 });
  const tm = sEl(svg, 'text', { 'font-family': 'Inter,Arial', 'font-weight': 900, 'font-size': 30, fill: '#fff' });
  const px = u => X0 + (X1 - X0) * u, py = u => Y1 - (Y1 - Y0) * f(u);
  return { wrap, h, k, pt: u => ({ x: x + px(u) * k, y: y + py(u) * k }), lp: u => ({ x: px(u) * k, y: py(u) * k }),
    upd(prog, showTm = true) { prog = cl(prog); const N = Math.max(2, Math.ceil(prog * 140)); let d = '';
      for (let i = 0; i <= N; i++) { const u = prog * i / N; d += (i ? 'L' : 'M') + px(u).toFixed(1) + ' ' + py(u).toFixed(1); }
      ln.setAttribute('d', d); ar.setAttribute('d', d + `L${px(prog).toFixed(1)} ${Y1}L${X0} ${Y1}Z`);
      dot.setAttribute('cx', px(prog)); dot.setAttribute('cy', py(prog)); dot.style.opacity = prog > .002 ? 1 : 0;
      const sec = Math.floor(prog * 35); tm.textContent = '0:' + String(sec).padStart(2, '0');
      tm.setAttribute('x', Math.min(px(prog) + 18, 600)); tm.setAttribute('y', Math.max(py(prog) - 22, 40)); tm.style.opacity = showTm && prog > .002 && prog < .995 ? 1 : 0; } };
}
/* zoom (grand mouvement) : amène le point (lx, ly) du panneau au centre (cx, cy) de l'écran, au facteur z */
const clipBox = root => { const c = bx(root, 0, 440, 1080, 1080, 'overflow:hidden'); c.dataset.bleed = ''; c.style.zIndex = 4; return c; };
const zoomTo = (C, x, y, lx, ly, z, p, cx = 540, cy = 900) => { const s = 1 + (z - 1) * p, tx = lerp(x, cx - lx * z, p), ty = lerp(y, cy - ly * z, p); C.wrap.style.left = '0px'; C.wrap.style.top = '0px'; C.wrap.style.transform = `translate(${tx.toFixed(1)}px,${ty.toFixed(1)}px) scale(${s.toFixed(4)})`; };
const anneau = (p, d, col = YE) => { const e = bx(p, 0, 0, d, d, `border-radius:50%;border:10px solid ${col};box-shadow:0 0 26px ${col}`); e.style.zIndex = 8; e.dataset.bleed = ''; return e; };
const ringAt = (e, x, y, d, t, a) => { const p = P(t, a, .35); e.style.opacity = cl(p * 3); e.style.transform = `translate(${(x - d / 2).toFixed(1)}px,${(y - d / 2).toFixed(1)}px) scale(${(1.5 - .5 * eoBack(p) + .04 * Math.sin(t * 6) * cl(p)).toFixed(3)})`; e.style.visibility = p <= 0 ? 'hidden' : 'visible'; };
const rise25 = (e, t, a, dy = 140) => { const p = P(t, a, .45); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${((1 - eoBack(p)) * dy).toFixed(1)}px) scale(${(.92 + .08 * eoBack(p)).toFixed(3)})`; e.style.visibility = p <= 0 ? 'hidden' : 'visible'; };
const CROSS25 = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M14 14l20 20M34 14L14 34" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>';
const CHECK25 = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M12 25l8 8 16-18" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>';
/* pastille « erreur n » : grand rond rouge avec le numéro, puis une croix qui tombe dessus */
function erreurBadge(p, n, x, y) {
  const b = bx(p, x, y, 150, 150, `border-radius:50%;background:${R25};box-shadow:0 16px 40px rgba(229,56,59,.45)`); b.style.zIndex = 9; b.dataset.bleed = '';
  ui(b, String(n), 0, 0, 150, 150, 'justify-content:center;font:900 92px/1 var(--font);color:#fff');
  const c = bx(p, x + 96, y - 14, 74, 74, `border-radius:50%;background:#0F1020;padding:12px;box-shadow:0 8px 20px rgba(0,0,0,.3)`); c.innerHTML = CROSS25; c.style.zIndex = 10;
  return (t, a, ac) => { const q = P(t, a, .45); b.style.opacity = cl(q * 3); b.style.transform = `scale(${(.3 + .7 * eoBack(q)).toFixed(3)}) rotate(${((1 - eo(q)) * -40).toFixed(1)}deg)`; b.style.visibility = q <= 0 ? 'hidden' : 'visible';
    const r = P(t, ac, .35); c.style.opacity = cl(r * 3); c.style.transform = `scale(${(2 - eoBack(r)).toFixed(3)})`; c.style.visibility = r <= 0 ? 'hidden' : 'visible'; };
}
/* formes des courbes (illustrations) */
const F_HOOK = u => u < .085 ? 1 - .9 * u : u < .17 ? lerp(.92, .24, io((u - .085) / .085)) : .24 - .12 * (u - .17) / .83;
const F_E1 = u => u < .07 ? 1 - .72 * Math.pow(u / .07, .7) : .28 - .14 * (u - .07) / .93;
const F_E2 = u => 1 - .9 * Math.pow(u, .85);
const F_E3 = u => u < .48 ? 1 - .24 * u / .48 : u < .56 ? lerp(.76, .27, io((u - .48) / .08)) : .27 - .08 * (u - .56) / .44;
const F_OK = u => 1 - .1 * Math.sqrt(u) - .14 * u;

/* ----- 0 — ouverture (1 s) : la couverture en calques ----- */
scene('intro', [], introCover);

/* ----- 1 — hook : la grande courbe s'effondre, zoom sur la chute ----- */
scene('hook', ['Mille vues', 'Partis avant la 5e seconde'], (root, m) => {
  const s = S(m, 's0');
  const tP = wt(s, 'presque'), tC = wt(s, 'cinquième');
  const hd = titres(root, [['Mille ' + kc('vues', VI25), m.start + .05], ['Partis avant la ' + kc('5e seconde', R25), tP - .05]]);
  const X = 40, Y = 30, C = courbe(clipBox(root), X, Y, 1000, F_HOOK);
  const sw = bx(root, 300, 1250, 480, 110, `border-radius:55px;background:${R25};box-shadow:0 16px 40px rgba(229,56,59,.45)`); sw.style.zIndex = 9; sw.dataset.bleed = '';
  ui(sw, 'Swipe', 0, 0, 480, 110, 'justify-content:center;font:900 60px/1 var(--font);color:#fff');
  const ring = anneau(root, 230);
  ev('thump', m.start + .05, { amp: .7 }); ev('whoosh', tP, { dur: .6 }); ev('thump', tP + .4, { amp: .8 }); ev('ding', tC, { f: 880 });
  const uAt = t => t < tP ? lerp(0, .085, P(t, m.start, tP - m.start)) : t < tP + .55 ? lerp(.085, .2, io(P(t, tP, .55))) : lerp(.2, 1, P(t, tP + .55, 1.0));
  return t => { hd(t); C.upd(uAt(t), t < tP + .2);
    const z = io(P(t, tP + .2, .7)); const L = C.lp(.13);
    if (z > 0) zoomTo(C, X, Y, L.x, L.y, 1.9, z, 540, 420); else { C.wrap.style.left = X + 'px'; C.wrap.style.top = Y + 'px'; const q = P(t, m.start, .4); C.wrap.style.transform = `translateY(${((1 - eoBack(q)) * 120).toFixed(1)}px) scale(${(.94 + .06 * eoBack(q)).toFixed(3)})`; }
    ringAt(ring, 540, 860, 230, t, tP + .75);
    rise25(sw, t, tP + .45); sw.style.transform += ` rotate(${(-4 + 2 * Math.sin(t * 5)).toFixed(2)}deg)`; };
});

/* ----- 2 — erreur 1 : le logo avant le hook, 3 secondes vides ; courbe qui chute tout de suite ----- */
scene('e1', ["Erreur 1 : logo d'abord", '3 secondes vides'], (root, m) => {
  const s1 = S(m, 's1'), s2 = S(m, 's2');
  const hd = titres(root, [["Erreur 1 : logo " + kc("d'abord", R25), s1.start - .1], ['3 secondes ' + kc('vides', R25), s2.start - .1]]);
  const B = erreurBadge(root, 1, 470, 470);
  const ph = bx(root, 70, 520, 360, 640, 'border-radius:54px;background:#0F1020;border:12px solid #fff;box-shadow:0 30px 70px rgba(20,15,50,.35);overflow:hidden'); ph.style.zIndex = 5; ph.dataset.bleed = '';
  const lg = bx(ph, 98, 170, 140, 140, `border-radius:50%;background:${VI25};box-shadow:0 0 40px rgba(108,92,231,.8)`);
  lg.innerHTML = '<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M50 18l9 22 24 2-18 16 6 24-21-13-21 13 6-24-18-16 24-2z" fill="#fff"/></svg>';
  ui(ph, 'LOGO', 0, 340, 336, 60, 'justify-content:center;font:900 44px/1 var(--font);color:#fff;letter-spacing:.12em');
  const tmr = bx(ph, 78, 450, 180, 80, `border-radius:40px;background:${YE}`); tmr.dataset.count = '';
  const tmt = ui(tmr, '0:00', 0, 0, 180, 80, 'justify-content:center;font:900 46px/1 var(--font);color:#0F1020');
  const X = 470, Y = 680, C = courbe(root, X, Y, 570, F_E1);
  const tR = wt(s2, 'rien');
  ev('pop', s1.start); ev('whoosh', s1.start + .1, { dur: .45 }); [0, 1, 2].forEach(i => ev('tick', s2.start + .25 + i * .5, { f: 1200 })); ev('thump', tR, { amp: .7 });
  return t => { hd(t); B(t, s1.start, tR);
    rise25(ph, t, s1.start + .15); lg.style.transform = `rotate(${(t * 140) % 360}deg) scale(${(1 + .08 * Math.sin(t * 6)).toFixed(3)})`;
    const n = t < s2.start + .25 ? 0 : Math.min(3, 1 + Math.floor((t - s2.start - .25) / .5)); tmt.textContent = '0:0' + n; tmr.style.transform = `scale(${(1 + .12 * Math.max(0, Math.sin(((t - s2.start - .25) / .5) * Math.PI)) * (n > 0 && n < 3 ? 1 : 0)).toFixed(3)})`;
    rise25(C.wrap, t, s1.start + .3); C.upd(P(t, s1.start + .5, 2.2)); };
});

/* ----- 3 — erreur 2 : la première phrase ne pose aucune question ; pente continue ----- */
scene('e2', ['Erreur 2 : aucune question', 'Rien à attendre'], (root, m) => {
  const s3 = S(m, 's3'), s4 = S(m, 's4');
  const hd = titres(root, [['Erreur 2 : aucune ' + kc('question', R25), s3.start - .1], ['Rien à ' + kc('attendre', R25), s4.start - .1]]);
  const B = erreurBadge(root, 2, 880, 452);
  const bul = bx(root, 70, 480, 780, 190, 'border-radius:40px 40px 40px 8px;background:#fff;box-shadow:0 20px 50px rgba(20,15,50,.18)'); bul.style.zIndex = 5;
  const bt = ui(bul, '', 36, 0, 720, 190, 'font:800 40px/1.15 var(--font);color:#0F1020;white-space:nowrap');
  const PH = "« Aujourd'hui, je vais te parler de… »";
  const q = bx(root, 640, 700, 150, 150, 'border-radius:50%;background:#C9C6D8;box-shadow:0 10px 26px rgba(0,0,0,.15)'); q.style.zIndex = 6;
  ui(q, '?', 0, 0, 150, 150, 'justify-content:center;font:900 110px/1 var(--font);color:#fff');
  const qx = bx(root, 690, 750, 50, 50, ''); qx.innerHTML = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M6 6l36 36M42 6L6 42" stroke="#E5383B" stroke-width="8" stroke-linecap="round"/></svg>'; qx.style.zIndex = 7;
  const X = 140, Y = 880, C = courbe(root, X, Y, 800, F_E2);
  const tQ = wt(s3, 'question');
  ev('pop', s3.start); ev('ticks', s3.start + .4, { dur: 1.2 }); ev('thump', tQ, { amp: .6 });
  return t => { hd(t); B(t, s3.start, tQ + .3);
    rise25(bul, t, s3.start + .1); const n = Math.floor(PH.length * cl(P(t, s3.start + .4, 1.4))); bt.textContent = PH.slice(0, n);
    const pq = P(t, tQ - .1, .4); q.style.opacity = cl(pq * 3); q.style.transform = `scale(${(.3 + .7 * eoBack(pq)).toFixed(3)}) rotate(${(8 * Math.sin(t * 3)).toFixed(1)}deg)`; q.style.visibility = pq <= 0 ? 'hidden' : 'visible';
    const px = P(t, tQ + .25, .3); qx.style.opacity = cl(px * 3); qx.style.transform = `scale(${(3 - 2 * eoBack(px)).toFixed(3)})`; qx.style.visibility = px <= 0 ? 'hidden' : 'visible';
    rise25(C.wrap, t, s3.start + .35); C.upd(P(t, s3.start + .6, 3.6)); };
});

/* ----- 4 — erreur 3 : la réponse au milieu ; marche brutale ----- */
scene('e3', ['Erreur 3 : réponse au milieu', 'Plus de raison de rester'], (root, m) => {
  const s5 = S(m, 's5'), s6 = S(m, 's6');
  const hd = titres(root, [['Erreur 3 : ' + kc('réponse', R25) + ' au milieu', s5.start - .1], ['Plus de raison de ' + kc('rester', R25), s6.start - .1]]);
  const B = erreurBadge(root, 3, 50, 1180);
  const X = 40, Y = 520, C = courbe(root, X, Y, 1000, F_E3);
  const tA = wt(s5, 'réponse');
  const P0 = C.pt(.48);
  const flag = bx(root, P0.x - 140, P0.y - 190, 280, 96, `border-radius:48px;background:${YE};box-shadow:0 14px 34px rgba(0,0,0,.25)`); flag.style.zIndex = 9; flag.dataset.bleed = '';
  ui(flag, 'Réponse', 0, 0, 280, 96, 'justify-content:center;font:900 46px/1 var(--font);color:#0F1020');
  const Q = C.pt(.53), ring = anneau(root, 210, R25);
  ev('pop', s5.start); ev('ding', tA, { f: 1318 }); ev('whoosh', tA + .35, { dur: .5 }); ev('thump', tA + .7, { amp: .8 });
  const uAt = t => t < tA ? lerp(0, .46, P(t, s5.start + .3, tA - s5.start - .3)) : t < tA + .35 ? .46 + .02 * P(t, tA, .35) : t < tA + .9 ? lerp(.48, .58, io(P(t, tA + .35, .55))) : lerp(.58, 1, P(t, tA + .9, 1.6));
  return t => { hd(t); B(t, s5.start, s6.start);
    rise25(C.wrap, t, s5.start - .05); C.upd(uAt(t));
    rise25(flag, t, tA, 80); flag.style.transform += ` rotate(${(-3 + 2 * Math.sin(t * 4)).toFixed(2)}deg)`;
    ringAt(ring, Q.x, Q.y, 210, t, s6.start); };
});

/* ----- 5 — payoff : le hook dès la 1re seconde, la courbe reste haute ; « comme celui-ci » = retour au hook ----- */
scene('payoff', ['Le hook dès la 1re seconde', 'Comme celui-ci'], (root, m) => {
  const s7 = S(m, 's7'), s8 = S(m, 's8');
  const hd = titres(root, [['Le hook dès la ' + kc('1re seconde', G25), s7.start - .1], ['Comme ' + kc('celui-ci', VI25), s8.start - .1]]);
  const X = 40, Y = 30, C = courbe(clipBox(root), X, Y, 1000, F_OK, { col: '#5EE6A8' });
  const ok = bx(root, 860, 1080, 150, 150, `border-radius:50%;background:${G25};padding:24px;box-shadow:0 16px 40px rgba(14,143,95,.45)`); ok.innerHTML = CHECK25; ok.style.zIndex = 9; ok.dataset.bleed = '';
  const hk = bx(root, 0, 0, 260, 96, `border-radius:48px;background:${YE};box-shadow:0 14px 34px rgba(0,0,0,.25)`); hk.style.zIndex = 9; hk.dataset.bleed = '';
  ui(hk, 'Hook', 0, 0, 260, 96, 'justify-content:center;font:900 50px/1 var(--font);color:#0F1020');
  const ring = anneau(root, 230);
  const tH = wt(s7, 'hook');
  ev('pop', tH); ev('ding', s7.start + 1.6, { f: 1568 }); ev('whoosh', s8.start - .2, { dur: .55 }); ev('thump', s8.start + .3, { amp: .7 });
  return t => { hd(t); const z = io(P(t, s8.start - .25, .6)); C.upd(P(t, s7.start + .1, 1.7), z <= 0);
    const L = C.lp(.02);
    if (z > 0) zoomTo(C, X, Y, L.x, L.y, 1.9, z, 400, 420); else { C.wrap.style.left = X + 'px'; C.wrap.style.top = Y + 'px'; const q = P(t, m.start, .4); C.wrap.style.transform = `translateY(${((1 - eoBack(q)) * 120).toFixed(1)}px)`; }
    const pk = P(t, s7.start + 1.7, .4); ok.style.opacity = cl(pk * 3) * (1 - z); ok.style.transform = `scale(${(.3 + .7 * eoBack(pk)).toFixed(3)})`; ok.style.visibility = pk <= 0 ? 'hidden' : 'visible';
    const H0 = C.pt(.02); const hx = lerp(H0.x + 40, 400 + 150, z), hy = lerp(H0.y + 440 + 40, 860 + 150, z); const ph = P(t, tH, .4);
    hk.style.opacity = cl(ph * 3); hk.style.transform = `translate(${(hx - 50).toFixed(1)}px,${hy.toFixed(1)}px) scale(${(.4 + .6 * eoBack(ph)).toFixed(3)})`; hk.style.visibility = ph <= 0 ? 'hidden' : 'visible';
    ringAt(ring, 400, 860, 230, t, s8.start + .3); };
});

/* ----- 6 — appel : s'abonner (clic du curseur pixel jaune), la prochaine courbe en pointillé ----- */
scene('cta', ['Abonne-toi', 'La courbe du prochain'], (root, m) => {
  const s = S(m, 's9');
  const tM = wt(s, 'montre');
  const hd = titres(root, [[kc('Abonne-toi', YE), s.start - .1], ['La courbe du ' + kc('prochain', YE), tM - .1]]);
  const btn = bx(root, 190, 560, 700, 150, `border-radius:75px;background:${VI25};box-shadow:0 20px 50px rgba(108,92,231,.55)`); btn.style.zIndex = 6; btn.dataset.bleed = '';
  const bl = ui(btn, "S'abonner", 0, 0, 700, 150, 'justify-content:center;font:900 70px/1 var(--font);color:#fff');
  const X = 190, Y = 820, C = courbe(root, X, Y, 700, u => 1 - .06 * u - .04 * Math.sin(u * 9) * u, { col: YE });
  const qm = bx(root, 0, 0, 110, 110, `border-radius:50%;background:${YE};box-shadow:0 10px 26px rgba(0,0,0,.35)`); qm.style.zIndex = 8; ui(qm, '?', 0, 0, 110, 110, 'justify-content:center;font:900 76px/1 var(--font);color:#0F1020');
  const tK = s.start + .75;
  const hand = makeHand(root, handPath({ t: s.start, x: 900, y: 1420 }, [{ t: tK, x: 700, y: 640 }], { t: m.end, x: 760, y: 700 }), [tK]);
  ev('pop', s.start); ev('tick', tK, { f: 1500 }); ev('ding', tK + .1, { f: 1318 });
  return t => { hd(t); rise25(btn, t, s.start - .1); hand.upd(t);
    const on = t >= tK; btn.style.background = on ? G25 : VI25; bl.textContent = on ? 'Abonné' : "S'abonner";
    rise25(C.wrap, t, tM - .2); C.upd(P(t, tM, 1.0), false); const E = C.pt(Math.max(.01, P(t, tM, 1.0)));
    const pq = P(t, tM + .9, .35); qm.style.opacity = cl(pq * 3); qm.style.transform = `translate(${(E.x - 20).toFixed(1)}px,${(E.y - 130).toFixed(1)}px) scale(${(.3 + .7 * eoBack(pq)).toFixed(3)})`; qm.style.visibility = pq <= 0 ? 'hidden' : 'visible'; };
});
