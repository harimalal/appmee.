/* ===== reel n°11 v2 — Le match : quel outil vidéo IA selon ce que tu veux faire, ton métier, et les pièges
   Source unique : src/content/blog/compare_2026-08-07_video-ia-generation-montage-2026.md (blocs « 6 usages », « Recommandations par profil », « Red flags »).
   v2 (retour de Hari) : vrais logos dans des carrés blancs, cases blanches contrastées, plus d'encarts, aucun texte hors de sa case ; fond « scene » (sombre doré) ou « creme ».
   Instants des questions (Q) et des noms d'outils (T) relevés sur les silences de la voix (ffmpeg silencedetect, en s depuis le début de la phrase). ===== */
const PEND = []; window.__wait = () => Promise.all(PEND.splice(0));
/* logo réel (assets/logos/<k>.png) ou, à défaut, initiale dans la couleur indiquée (InVideo, Pictory, Lumen5 : logos non récupérables depuis le bac à sable) */
const TOOLS = { synthesia: ['Synthesia', 'logo'], runway: ['Runway', 'logo'], capcut: ['CapCut', 'logo'], descript: ['Descript', 'logo'], heygen: ['HeyGen', 'logo'], pictory: ['Pictory', '#F2994A'], invideo: ['InVideo', '#E84393'], lumen5: ['Lumen5', '#19A974'] };
const ORDER = ['synthesia', 'runway', 'capcut', 'descript', 'heygen', 'pictory', 'invideo', 'lumen5'];
const ROW_Y = i => 636 + i * 110, BADGE = 92;
const INK = getComputedStyle(document.body).getPropertyValue('--fg').trim() || '#fff';
function badge(parent, k, x, y, d = BADGE) {
  const [n, c] = TOOLS[k]; const e = mk(parent, 'abs', null); e.dataset.deco = ''; place(e, x, y, d, d);
  e.style.cssText += `;border-radius:${d * .26}px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 30px rgba(0,0,0,.28),0 2px 6px rgba(0,0,0,.12)`;
  if (c === 'logo') { const i = img(e, `assets/logos/${k}.png`); i.style.cssText += `;width:${d * .66}px;height:${d * .66}px;object-fit:contain`; }
  else { const s = mk(e, null, n[0]); s.style.cssText = `font:900 ${d * .56}px/1 var(--font);color:${c};letter-spacing:-.04em`; }
  return e;
}
/* colonne des outils, à gauche : carré blanc + nom, sans encart */
function toolCol(root, tIn, used = ORDER) {
  const rows = ORDER.map((k, i) => { const b = badge(root, k, 280, ROW_Y(i)); const t = txt(root, 'mtool', TOOLS[k][0], 84, ROW_Y(i), 180, BADGE);
    t.style.cssText += `;display:flex;align-items:center;justify-content:flex-end;font:800 32px/1 var(--font);color:var(--fg);letter-spacing:-.02em`; return { k, b, t, on: used.includes(k) }; });
  return (t, hot) => rows.forEach(({ k, b, t: tx, on }, i) => { const p = P(t, tIn + i * .06, .4), h = hot === k ? 1 : 0;
    put(b, { y: (1 - eoBack(p)) * 90, s: 1 + .14 * h, op: cl(p * 3) * (on ? 1 : .3) }); put(tx, { y: (1 - eoBack(p)) * 90, x: -10 * h, op: cl(p * 3) * (on ? 1 : .3) });
    b.style.outline = h ? '6px solid var(--yellow)' : 'none'; b.style.outlineOffset = '3px'; });
}
/* grille de cases blanches, à droite : intitulé en haut, emplacement du logo, nom de l'outil sous le logo (tout dans la case) */
function matchGrid(root, items, opt = {}) {
  const red = !!opt.red, W = 255, H = red ? 404 : 288, G = 16, X0 = 402, Y0 = 636;
  return items.map((it, i) => { const x = X0 + (i % 2) * (W + G), y = Y0 + Math.floor(i / 2) * (H + G);
    const c = mk(root, 'abs', null); c.dataset.deco = ''; c.dataset.box = ''; place(c, x, y, W, H);
    c.style.cssText += `;border-radius:28px;background:#fff;box-shadow:0 18px 40px rgba(60,35,15,.22),0 3px 8px rgba(60,35,15,.10),0 0 0 2px rgba(120,90,60,.14);border:5px solid ${red ? 'var(--red)' : '#fff'}`;
    const lb = txt(root, 'mlab', it.label, x + 18, y + 18, W - 36, 74); lb.style.cssText += `;display:flex;align-items:center;justify-content:center;text-align:center;font:900 ${it.fs || 32}px/1.06 var(--font);color:#0F1020;letter-spacing:-.02em`;
    const D = 100, sx = x + W / 2 - D / 2, sy = y + (red ? 150 : 100);
    const slot = mk(root, 'abs', null); slot.dataset.deco = ''; place(slot, sx, sy, D, D); slot.style.cssText += ';border-radius:26px;border:4px dashed #CFCDE0';
    const nm = txt(root, 'mname', TOOLS[it.tool][0], x + 14, sy + D + 14, W - 28, 36); nm.style.cssText += `;display:flex;justify-content:center;align-items:center;font:900 28px/36px var(--font);color:${red ? 'var(--red)' : '#0E8F5F'}`;
    const fly = badge(root, it.tool, 0, 0, D); fly.style.zIndex = 5; [c, lb, slot, nm].forEach(e => e.style.zIndex = 10);
    const x0 = 280 + BADGE / 2 - D / 2, y0 = ROW_Y(ORDER.indexOf(it.tool)) + BADGE / 2 - D / 2;
    let flag = null; if (red) { flag = mk(root, 'abs', '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M14 14l20 20M34 14L14 34" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>'); flag.dataset.deco = ''; place(flag, sx + D - 18, sy - 22, 48, 48); flag.style.cssText += ';border-radius:50%;background:var(--red);padding:8px;z-index:31;box-shadow:0 6px 14px rgba(0,0,0,.25)'; }
    return { it, upd(t, out = 0) { const pin = P(t, it.tq, .4), pf = P(t, it.tt, .5), land = pf >= 1;
        [c, lb, slot].forEach(e => put(e, { y: (1 - eoBack(pin)) * 140 + Math.sin(t * 1.4 + i) * 3 * pin, s: .85 + .15 * eoBack(pin), op: cl(pin * 3) * (1 - out) }));
        const k = io(pf), fx = lerp(x0, sx, k), fy = lerp(y0, sy, eo(cl(pf * 1.7))), s = 1 + .12 * Math.sin(Math.PI * pf) + (land ? .08 * Math.sin(P(t, it.tt + .5, .3) * Math.PI) : 0);
        const shake = red && land ? Math.sin(t * 60) * 8 * (1 - P(t, it.tt + .5, .5)) : 0;
        fly.style.transform = `translate(${fx + shake}px,${fy + Math.sin(t * 1.4 + i) * 3 * pin}px) scale(${s})`; fly.style.opacity = pf > 0 ? 1 - out : 0; fly.style.zIndex = fx > x - 24 ? 30 : 5;
        slot.style.opacity = land ? 0 : cl(pin * 3);
        c.style.borderColor = red ? 'var(--red)' : (land ? 'var(--green)' : '#fff');
        put(nm, { y: (1 - eoBack(P(t, it.tt + .4, .35))) * 24 + Math.sin(t * 1.4 + i) * 3 * pin, op: cl(P(t, it.tt + .4, .35) * 3) * (1 - out) });
        if (flag) put(flag, { s: .3 + .7 * eoBack(P(t, it.tt + .55, .35)), op: cl(P(t, it.tt + .55, .3) * 3) * (1 - out) });
      } };
  });
}
const hotAt = (cases, t) => { let h = null; cases.forEach(c => { if (t >= c.it.tt - .1 && t < c.it.tt + .7) h = c.it.tool; }); return h; };

/* ----- 1 — hook : quel outil prendre ? ----- */
scene('hook', ['Quel outil prendre ?', 'Voilà le match', ...ORDER.map(k => TOOLS[k][0])], (root, m) => {
  const s1 = S(m, 's1'), D = dv(s1), tM = s1.start + D * .76;
  const lab = swap(root, 'lbl', [{ html: 'Quel outil prendre ?', a: s1.start + .05 }, { html: 'Voilà le <span class="hl" style="margin:0 .1em">match</span>', a: tM, upd: (e, t) => hlSet(e, P(t, tM + .3, .4)) }], 84, 304, 846, 150);
  const col = toolCol(root, s1.start + .15);
  const qs = Array.from({ length: 6 }, (_, i) => { const e = mk(root, 'abs', '<span>?</span>'); e.dataset.deco = ''; place(e, 402 + (i % 2) * 271, 636 + Math.floor(i / 2) * 304, 255, 288);
    e.style.cssText += ';border-radius:28px;background:#fff;box-shadow:0 18px 40px rgba(60,35,15,.22),0 0 0 2px rgba(120,90,60,.14);display:flex;align-items:center;justify-content:center;font:900 120px/1 var(--font);color:#D9D6EC'; return e; });
  scrim(root, 'mid');
  ev('whoosh', m.start + .15, { dur: .5, up: true }); ORDER.forEach((_, i) => ev('tick', s1.start + .15 + i * .06, { f: 1500 + i * 90 })); qs.forEach((_, i) => ev('pop', s1.start + D * .35 + i * .1)); ev('ding', tM + .2, { f: 1568 });
  return t => { lab(t); col(t, ORDER[Math.floor(t * 3) % 8]);
    qs.forEach((e, i) => { const p = P(t, s1.start + D * .35 + i * .1, .4); put(e, { y: (1 - eoBack(p)) * 120 + Math.sin(t * 2 + i) * 4, s: (.8 + .2 * eoBack(p)) * (1 + .04 * Math.sin(t * 5 + i)), op: cl(p * 3) }); }); };
});

/* ----- 2 — si tu veux… prends ça (cas d'usage) ----- */
const US = [['Formation', 'synthesia'], ['Pub', 'runway'], ['Vidéos courtes', 'capcut'], ['Podcast', 'descript'], ['Traduire tes vidéos', 'heygen', 32], ['Article en vidéo', 'pictory', 32]];
const Q2 = [0, 2.02, 3.62, 5.62, 7.42, 9.40], T2 = [.93, 2.72, 4.77, 6.46, 8.50, 10.60];
scene('usages', ['Si tu veux… prends ça', ...US.map(u => u[0]), ...ORDER.map(k => TOOLS[k][0])], (root, m) => {
  const s2 = S(m, 's2');
  const lab = swap(root, 'lbl', [{ html: 'Si tu veux… prends ça', a: m.start + .1 }], 84, 304, 846, 150);
  const col = toolCol(root, m.start - 1, ['synthesia', 'runway', 'capcut', 'descript', 'heygen', 'pictory']);
  const cases = matchGrid(root, US.map(([label, tool, fs], i) => ({ label, tool, fs, tq: s2.start + Q2[i] - .1, tt: s2.start + T2[i] - .05 })));
  scrim(root, 'mid');
  cases.forEach(c => { ev('pop', c.it.tq + .05); ev('whoosh', c.it.tt, { dur: .35 }); ev('ding', c.it.tt + .48, { f: 1318 }); });
  return t => { lab(t); col(t, hotAt(cases, t)); cases.forEach(c => c.upd(t)); };
});

/* ----- 3 — selon ton métier ----- */
const ME = [['Créateur solo', 'capcut'], ['Équipe formation', 'synthesia', 32], ['Marque multilingue', 'heygen', 30], ['Motion designer', 'runway', 32], ['Podcaster', 'descript'], ['Marketeur pressé', 'invideo', 32]];
const Q4 = [0, 2.22, 4.53, 6.97, 9.34, 11.47], T4 = [1.19, 3.39, 5.91, 8.27, 10.41, 12.83];
scene('metiers', ['Selon ton métier', ...ME.map(u => u[0]), ...ORDER.map(k => TOOLS[k][0])], (root, m) => {
  const s3 = S(m, 's3'), s4 = S(m, 's4');
  const lab = swap(root, 'lbl', [{ html: 'Selon ton métier', a: s3.start + .05 }], 84, 304, 846, 150);
  const col = toolCol(root, m.start - 1, ['synthesia', 'runway', 'capcut', 'descript', 'heygen', 'invideo']);
  const cases = matchGrid(root, ME.map(([label, tool, fs], i) => ({ label, tool, fs, tq: s4.start + Q4[i] - .1, tt: s4.start + T4[i] - .05 })));
  scrim(root, 'mid');
  cases.forEach(c => { ev('pop', c.it.tq + .05); ev('whoosh', c.it.tt, { dur: .35 }); ev('ding', c.it.tt + .48, { f: 1318 }); });
  return t => { lab(t); col(t, hotAt(cases, t)); cases.forEach(c => c.upd(t)); };
});

/* ----- 4 — attention aux pièges (red flags) ----- */
const RF = [['Crédits mangés', 'invideo'], ['Cher', 'synthesia'], ['Techno datée', 'lumen5'], ['Vidéos ratées', 'runway']];
const T6 = [0, 1.83, 3.40, 5.25];
scene('pieges', ['Attention aux pièges', ...RF.map(u => u[0]), ...ORDER.map(k => TOOLS[k][0])], (root, m) => {
  const s5 = S(m, 's5'), s6 = S(m, 's6');
  const lab = swap(root, 'lbl', [{ html: 'Attention aux pièges', a: s5.start + .05 }], 84, 304, 846, 150);
  const col = toolCol(root, m.start - 1, ['synthesia', 'runway', 'invideo', 'lumen5']);
  const cases = matchGrid(root, RF.map(([label, tool], i) => ({ label, tool, tq: s5.start + .3 + i * .12, tt: s6.start + T6[i] + .1 })), { red: true, h: 400 });
  scrim(root, 'mid');
  cases.forEach(c => { ev('pop', c.it.tq + .05); ev('whoosh', c.it.tt, { dur: .35 }); ev('thump', c.it.tt + .48, { amp: .7 }); ev('tick', c.it.tt + .6, { f: 900 }); });
  return t => { lab(t); col(t, hotAt(cases, t)); cases.forEach(c => c.upd(t)); };
});

/* ----- 5 — appel : commente « match » ----- */
scene('cta', ['Commente « match »', 'match', 'Tu veux le match pour tes outils ?'], (root, m) => {
  const k1 = S(m, 'k1');
  const lab = swap(root, 'lbl w', [{ html: 'Commente « <span class="hl" style="margin:0 .12em">match</span> »', a: k1.start, upd: (e, t) => hlSet(e, P(t, k1.start + .5, .45)) }], 84, 304, 846, 150);
  const bs = ORDER.map((k, i) => badge(root, k, 84 + (i % 4) * 214, 580 + Math.floor(i / 4) * 170, 140));
  const cm = mk(root, 'abs cm', '<div class="av"></div><div class="tx ty" style="font-size:96px"></div><div class="snd">' + ICON.send() + '</div>'); place(cm, 84, 960, 846, 210);
  const ty = cm.querySelector('.ty'), snd = cm.querySelector('.snd');
  const tag = txt(root, 'lbl w', 'Tu veux le match pour tes outils ?', 84, 1260, 846, 220); tag.style.fontSize = '56px';
  const WORD = 'match', typeAt = k1.start + 1.0, ST = .15;
  ev('whoosh', m.start + .3, { dur: .5 }); bs.forEach((_, i) => ev('pop', m.start + .4 + i * .07));
  WORD.split('').forEach((_, i) => ev('tick', typeAt + i * ST, { f: 2600 + i * 70 })); ev('pop', typeAt + WORD.length * ST + .3); ev('ding', typeAt + WORD.length * ST + .4, { f: 1174 }); ev('ding', k1.start + 3.6, { f: 1568 });
  return t => {
    lab(t);
    bs.forEach((e, i) => { const p = P(t, m.start + .4 + i * .07, .45); put(e, { y: (1 - eoBack(p)) * 200 + Math.sin(t * 1.6 + i) * 6 * p, r: Math.sin(t + i) * 3 * p, s: .6 + .4 * eoBack(p), op: cl(p * 3) }); });
    const p = P(t, m.start + .9, .5); put(cm, { y: (1 - eoBack(p)) * 300, s: .94 + .06 * eoBack(p), op: cl(p * 3) });
    ty.textContent = WORD.slice(0, Math.floor(cl((t - typeAt) / ST, 0, WORD.length)));
    const sp = P(t, typeAt + WORD.length * ST + .3, .3); snd.style.transform = `scale(${1 + .25 * Math.sin(sp * Math.PI)})`; snd.style.background = sp >= 1 ? 'var(--green)' : 'var(--violet)';
    const q = P(t, typeAt + WORD.length * ST + .8, .5); put(tag, { y: (1 - eoBack(q)) * 90, op: cl(q * 2.4) });
  };
});
