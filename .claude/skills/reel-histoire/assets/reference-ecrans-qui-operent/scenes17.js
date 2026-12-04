/* ===== reel n°17 — « Je monte mes reels avec Claude Code » : tendance n°1 de novembre 2026 (Instagram, TikTok, YouTube), tutoriel en 5 étapes
   v2 (retour de Hari) : AUCUN code à l'écran ; chaque étape = une demande en français à Claude Code + un vrai résultat (tendances réelles, sources vérifiées, script du n°16, reels réels).
   Retour de Hari : toujours montrer le résultat réel (au début ET à la fin), plusieurs exemples. Outils et coûts vérifiés (claude.com/pricing, ai.google.dev). ===== */
/* ===== commun (30/11, retours de Hari) : ouverture jamais figée + sous-titres en bas, sur une ligne, mot surligné de la couleur de la scène ===== */
/* --- sous-titres : groupes de mots (une ligne), qui défilent ; le mot dit est surligné de la couleur de la scène --- */
const SUB_Y = 1552, SUB_H = 104, SUB_FS = 62, SUB_W = 780;
const subAccent = id => { const o = ORIG[id] || ORIG.intro; const m = /rgba?\((\d+),\s*(\d+),\s*(\d+)/.exec(o[1]); return m ? `rgb(${m[1]},${m[2]},${m[3]})` : '#6C5CE7'; };
(function subsInit() {
  const raw = []; TL.scenes.forEach(sc => sc.sent.forEach(s => (s.words || []).forEach(w => raw.push({ w: w.w, t0: w.t0, t1: w.t1, sc: sc.id, se: s.id }))));
  const W = []; let pre = '';
  raw.forEach(x => {
    if (/^[«“(]+$/.test(x.w)) { pre += x.w + ' '; return; }
    if (/^[»”):;!?.,…—–-]+$/.test(x.w)) { if (W.length) W[W.length - 1].w += (/^[»:;!?]/.test(x.w) ? ' ' : '') + x.w; return; }
    W.push(Object.assign({}, x, { w: pre + x.w.replace(/\s*([»:;!?])$/, ' $1') })); pre = '';
  });
  const cv = document.createElement('canvas').getContext('2d'); cv.font = `900 ${SUB_FS}px 'Inter Display','Inter','Helvetica Neue',Arial,sans-serif`;
  const width = ws => cv.measureText(ws.map(x => x.w).join(' ')).width + ws.length * 12;
  const G = []; let cur = [];
  W.forEach((x, i) => {
    const prev = cur[cur.length - 1];
    if (cur.length && (cur.length >= 4 || prev.se !== x.se || x.t0 - prev.t1 > .45 || width([...cur, x]) > SUB_W)) { G.push(cur); cur = []; }
    cur.push(x); if (/[.,:;!?»…]$/.test(x.w) && cur.length >= 2) { G.push(cur); cur = []; }
  });
  if (cur.length) G.push(cur);
  const grp = G.map((ws, i) => { const nx = G[i + 1]; const t0 = ws[0].t0 - .06, last = ws[ws.length - 1]; return { ws, t0, end: nx ? Math.min(nx[0].t0 - .06, last.t1 + .6) : last.t1 + .8 }; });
  const layer = mk(stage, 'abs', null); layer.style.cssText += ';left:0;top:0;width:1080px;height:1920px;z-index:102;pointer-events:none';
  const box = txt(layer, 'sub', '', (1080 - 900) / 2, SUB_Y, 900, SUB_H); box.dataset.deco = ''; box.dataset.bleed = '';
  box.style.cssText += `;display:flex;align-items:center;justify-content:center;white-space:nowrap;font:900 ${SUB_FS}px/1 var(--font);letter-spacing:-.02em;color:#fff`;
  const bar = document.createElement('div'); bar.style.cssText = 'display:flex;align-items:center;gap:0 .14em;padding:14px 20px;border-radius:30px;background:rgba(15,16,32,.86);box-shadow:0 14px 34px rgba(15,16,32,.30)'; box.appendChild(bar);
  let shown = -1, spans = [];
  window.__subs = t => {
    const k = grp.findIndex(g => t >= g.t0 && t < g.end);
    if (k !== shown) { shown = k; bar.innerHTML = ''; spans = k < 0 ? [] : grp[k].ws.map(x => { const s = document.createElement('span'); s.textContent = x.w; s.style.cssText = 'padding:.1em .16em;border-radius:16px'; bar.appendChild(s); return s; }); }
    if (k < 0) { box.style.opacity = 0; return; }
    /* pendant la poussée entre deux scènes, le contenu qui monte traverse la bande : sous-titres masqués le temps de la transition */
    const tr = TL.scenes.slice(1).some(sc => t >= sc.start - .02 && t < sc.start + .47);
    const g = grp[k], p = P(t, Math.max(g.t0, ...TL.scenes.slice(1).filter(sc => sc.start <= t).map(sc => sc.start + .47)), .16); box.style.opacity = tr ? 0 : cl(p * 2.5); box.style.transform = `translateY(${(1 - eo(p)) * 26}px)`;
    g.ws.forEach((x, i) => { const nx = g.ws[i + 1]; const on = t >= x.t0 - .03 && (nx ? t < nx.t0 - .03 : t < g.end); const s = spans[i];
      s.style.background = on ? subAccent(x.sc) : 'transparent'; });
  };
})();

/* --- ouverture : la couverture découpée en calques (image 0 = la couverture), puis tout bouge : zoom avant (fond plus lent),
       logos ou bulles qui rebondissent l'un après l'autre et flottent, la pastille monte au centre, le bloc du bas se lève pour laisser
       la place aux sous-titres, et zoom « punch » vers la scène suivante --- */
function introCover(root, m) {
  const t0 = m.start, E = m.end - m.start;
  const lay = (parent, L) => { const d = mk(parent, 'abs', null); d.dataset.deco = ''; d.dataset.bleed = ''; place(d, L.x, L.y, L.w, L.h); const i = img(d, `assets/layers/${L.k}.png`); i.style.cssText += ';display:block;width:100%;height:100%';
    if (L.cx != null) d.style.transformOrigin = `${L.cx - L.x}px ${L.cy - L.y}px`; return d; };
  const bg = lay(root, LAYERS.find(l => l.k === 'bg')); bg.style.transformOrigin = '50% 40%';
  const fg = mk(root, 'abs', null); fg.dataset.deco = ''; fg.dataset.bleed = ''; place(fg, 0, 0, 1080, 1920); fg.style.transformOrigin = '540px 760px';
  const get = k => LAYERS.filter(l => l.k.startsWith(k));
  const TT = get('ttl').map(L => lay(fg, L)), IT = get('it').map(L => ({ L, e: lay(fg, L) })), TG = get('tag').map(L => ({ L, e: lay(fg, L) })), PL = get('pill').map(L => ({ L, e: lay(fg, L) }));
  const BR = get('brand').map(L => lay(root, L));
  const low = Math.max(...IT.map(o => o.L.y + o.L.h - 80), ...TG.map(o => o.L.y + o.L.h - 80));
  const LIFT = Math.max(0, low - 1536);
  const tL = t0 + .15, tIt = IT.map((_, i) => t0 + .3 + i * .14), tPl = t0 + .12, tTg = t0 + .9, tEnd = m.end - .42;
  ev('thump', tL, { amp: .6 }); tIt.forEach((a, i) => { ev('pop', a, { amp: .55 }); if (i % 2 === 0) ev('ding', a + .06, { f: 1046 + i * 130, amp: .45 }); });
  ev('whoosh', tPl, { dur: .5 }); ev('pop', tPl + .45); ev('whoosh', tEnd + .05, { dur: .5 });
  return t => {
    const z = io(P(t, tL, Math.max(.5, tEnd - tL))), pu = P(t, tEnd, .42), punch = pu * pu;
    bg.style.transform = `scale(${1 + .2 * z + .35 * punch})`;
    fg.style.transform = `scale(${(1 + .07 * z) * (1 + 1.3 * punch)})`; fg.style.opacity = 1 - punch;
    TT.forEach(e => { const p = P(t, t0 + .22, .5); e.style.transform = `scale(${1 + .07 * Math.sin(Math.PI * p)}) translateY(${Math.sin(t * 1.6) * 5 * cl((t - t0) * 2)}px)`; });
    const lift = -LIFT * eo(P(t, tL, .6)), fl = cl((t - tL) * 2);
    IT.forEach(({ e }, i) => { const p = P(t, tIt[i], .45);
      e.style.transform = `translate(${Math.cos(t * 1.7 + i * 1.3) * 6 * fl}px,${lift + Math.sin(t * 2.1 + i * 1.1) * 10 * fl}px) rotate(${10 * Math.sin(Math.PI * p) * (i % 2 ? -1 : 1) + Math.sin(t * 1.4 + i) * 1.5 * fl}deg) scale(${1 + .2 * Math.sin(Math.PI * p)})`; });
    TG.forEach(({ e }) => { const p = P(t, tTg, .6); e.style.transform = `translateY(${lift}px) rotate(${8 * Math.sin(Math.PI * 2 * p) * (1 - p)}deg) scale(${1 + .1 * Math.sin(Math.PI * p)})`; });
    PL.forEach(({ L, e }) => { const p = eoBack(P(t, tPl, .55)), dy = (800 - (L.cy || 800)) * p; e.style.transform = `translateY(${dy + Math.sin(t * 1.9) * 6 * cl((t - tPl - .5) * 2)}px) scale(${1 + .08 * Math.sin(Math.PI * P(t, tPl + .4, .4))})`; });
  };
}

const PEND = []; window.__wait = () => Promise.all(PEND.splice(0));
const TOOLS = { claude: ['Claude', 'logo'] };
const ORDER = ['claude'];
const TILE = 96, LAB_Y = 292, LAB_H = 120;
const INK = '#0F1020', MUTED = '#6A6B80', LINE = '#E4E2EE', SOFT = '#F2F1F7';
function badge(parent, k, x, y, d = TILE) {
  const [n, c] = TOOLS[k]; const e = mk(parent, 'abs', null); e.dataset.deco = ''; place(e, x, y, d, d);
  e.style.cssText += `;border-radius:${d * .26}px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 ${d * .1}px ${d * .26}px rgba(20,15,50,.16)`;
  const i = img(e, `assets/logos/${k}.png`); i.style.cssText += `;width:${d * .64}px;height:${d * .64}px;object-fit:contain`;
  return e;
}
/* mot de la voix → instant (début du n-ième mot qui contient `sub`) */
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const wt = (s, sub, n = 0) => { const k = norm(sub); const w = s.words.filter(x => norm(x.w).includes(k))[n]; return w ? w.t0 : s.start; };
/* briques d'interface */
const card = (root, x, y, w, h) => { const c = mk(root, 'abs', null); c.dataset.deco = ''; place(c, x, y, w, h); c.style.cssText += ';background:#fff;border-radius:40px;box-shadow:0 18px 48px rgba(20,15,50,.14);overflow:hidden'; return c; };
const ui = (parent, html, x, y, w, h, css = '') => { const e = txt(parent, 'ui', html, x, y, w, h); e.style.cssText += ';display:flex;align-items:center;color:' + INK + ';letter-spacing:-.015em;' + css; return e; };
const pill = (parent, html, x, y, w, h, bg = 'var(--yellow)', fs = 30) => ui(parent, html, x, y, w, h, `justify-content:center;border-radius:999px;background:${bg};font:900 ${fs}px/1 var(--font)`);
const logoAt = (parent, k, x, y, d) => { const i = img(parent, `assets/logos/${k}.png`); i.style.cssText += `;position:absolute;left:${x}px;top:${y}px;width:${d}px;height:${d}px;object-fit:contain`; return i; };
const dots = (parent, x, y) => { const e = mk(parent, 'abs', '<i></i><i></i><i></i>'); e.dataset.deco = ''; place(e, x, y, 130, 50); e.style.cssText += ';display:flex;gap:14px;align-items:center';
  [...e.children].forEach(d => d.style.cssText = 'width:22px;height:22px;border-radius:50%;background:#B9B6CC;display:block'); return e; };
const dotsUpd = (e, t, a, b) => { const on = t >= a && t < b; e.style.opacity = on ? 1 : 0; [...e.children].forEach((d, i) => d.style.transform = `translateY(${on ? -8 * Math.max(0, Math.sin(t * 9 - i * .9)) : 0}px)`); };
const pop = (e, t, a, dy = 60) => { const p = P(t, a, .4); put(e, { y: (1 - eoBack(p)) * dy + Math.sin(t * 1.5 + a) * 6 * p, s: (.94 + .06 * eoBack(p)) * (1 + .008 * Math.sin(t * 1.1 + a) * p), op: cl(p * 3) }); };
const typeIn = (e, full, t, a, b) => { const n = Math.round(full.length * cl((t - a) / Math.max(.2, b - a))); e.textContent = full.slice(0, n); };
/* ----- vraie matière : extraits des reels 11 à 16 (15 i/s, 45 images), couvertures 1 à 16, images rendues du n°16, journaux réels du n°16 ----- */
const SHADOW = '0 24px 60px rgba(20,15,50,.30)';
const FR = (k, n) => `assets/clips/${k}/${String(n).padStart(2, '0')}.jpg`;
function vid(parent, key, x, y, w, h, rad = 30) {
  const d = mk(parent, 'abs vid', null); d.dataset.deco = ''; place(d, x, y, w, h);
  d.style.cssText += `;overflow:hidden;border-radius:${rad}px;box-shadow:${SHADOW};background:#0B1230;outline:5px solid #fff;outline-offset:-1px`;
  const i = img(d, FR(key, 1)); i.style.cssText += ';display:block;width:100%;height:100%;object-fit:cover';
  let cur = FR(key, 1);
  const set = (t, t0 = 0) => { const n = 1 + (Math.floor(Math.max(0, t - t0) * 15) % 45); const s = FR(key, n); if (s !== cur) { cur = s; i.src = s; PEND.push(i.decode().catch(() => {})); } };
  return { el: d, set };
}
const picture = (parent, src, x, y, w, h, rad = 22) => { const d = mk(parent, 'abs', null); d.dataset.deco = ''; place(d, x, y, w, h); d.style.cssText += `;overflow:hidden;border-radius:${rad}px;box-shadow:${SHADOW};background:#fff`;
  const i = img(d, src); i.style.cssText += ';display:block;width:100%;height:100%;object-fit:cover'; return d; };
/* carte sombre façon éditeur / terminal : barre de titre + lignes */
function darkCard(root, x, y, w, h, title) {
  const c = mk(root, 'abs', null); c.dataset.deco = ''; place(c, x, y, w, h); c.style.cssText += ';background:#0F1020;border-radius:34px;box-shadow:0 22px 60px rgba(15,16,32,.35);overflow:hidden';
  const bar = mk(c, 'abs', '<i></i><i></i><i></i>'); bar.dataset.deco = ''; place(bar, 30, 28, 120, 28); bar.style.cssText += ';display:flex;gap:14px';
  ['#FF5F57', '#FEBC2E', '#28C840'].forEach((col, i) => bar.children[i].style.cssText = `width:24px;height:24px;border-radius:50%;background:${col};display:block`);
  ui(c, title, 170, 16, w - 200, 52, 'font:700 34px/1 var(--mono);color:#8C8FA8');
  return c;
}
const codeLines = (c, lines, x, y, w, lh, fs = 32) => lines.map((html, i) => ui(c, html, x, y + i * lh, w, lh, `font:600 ${fs}px/1.2 var(--mono);color:#E6E6F0;white-space:pre`));
const K = s => `<span style="color:#9AD1FF">${s}</span>`, Sx = s => `<span style="color:#FFE08A">${s}</span>`, G = s => `<span style="color:#7BE0A8">${s}</span>`, Mu = s => `<span style="color:#8C8FA8">${s}</span>`;
const revealLines = (els, t, times) => els.forEach((e, i) => { const p = P(t, times[i], .25); e.style.opacity = cl(p * 2); e.style.transform = `translateX(${(1 - eo(p)) * 30}px)`; });
/* frise des 5 étapes (pastilles numérotées, sans texte hors des pastilles) */
function stepper(root, k) {
  const W = 5, d = 64, gap = (846 - W * d) / (W - 1);
  const ln = mk(root, 'abs', null); ln.dataset.deco = ''; place(ln, 84 + d / 2, 440 + d / 2 - 3, 846 - d, 6); ln.style.cssText += ';background:rgba(15,16,32,.10);border-radius:3px';
  const fill = mk(root, 'abs', null); fill.dataset.deco = ''; place(fill, 84 + d / 2, 440 + d / 2 - 3, 846 - d, 6); fill.style.cssText += ';background:var(--violet);border-radius:3px;transform-origin:0 50%';
  const dots = [...Array(W)].map((_, i) => { const e = ui(root, String(i + 1), 84 + i * (d + gap), 440, d, d, `justify-content:center;border-radius:50%;font:900 32px/1 var(--font);background:#fff;color:${MUTED};box-shadow:0 6px 16px rgba(20,15,50,.12)`); e.dataset.deco = ''; return e; });
  return (t, a) => { const p = eo(P(t, a, .6)); fill.style.transform = `scaleX(${((k - 1) + p) / (W - 1) * (k > 1 || p > 0 ? 1 : 0)})`; dots.forEach((e, i) => { const on = i < k - 1 || (i === k - 1 && t >= a); e.style.background = on ? 'var(--violet)' : '#fff'; e.style.color = on ? '#fff' : MUTED; e.style.transform = i === k - 1 ? `scale(${1 + .25 * Math.sin(P(t, a, .4) * Math.PI)})` : 'none'; }); };
}

/* ----- 0 — ouverture (retour de Hari : « ne reste pas sur l'image, que ça anime dans les 2 secondes ») :
   la couverture reconstruite en calques (image 0 = la couverture), puis zoom avant, logos qui jaillissent, reels qui se mettent à jouer,
   zoom « punch » dans la carte du milieu → les trois vrais reels qui tournent ----- */
const ORBIT = [['gemini', -310, -200], ['youtube', 310, -200], ['instagram', -380, 60], ['tiktok', 380, 60], ['ffmpeg', 0, -235]];
scene('intro', [], (root, m) => {
  const cov = mk(root, 'abs', null); cov.dataset.deco = ''; cov.dataset.bleed = ''; place(cov, 0, 0, 1080, 1920); cov.style.overflow = 'hidden';
  const ph = mk(cov, 'abs', null); ph.dataset.deco = ''; place(ph, 0, 0, 1080, 1920); ph.style.cssText += ';background:url(assets/photo-montage.jpg) center/cover no-repeat;filter:saturate(1.1);transform-origin:50% 40%';
  const vo = mk(cov, 'abs', null); vo.dataset.deco = ''; place(vo, 0, 0, 1080, 1920); vo.style.background = 'linear-gradient(rgba(8,8,14,.88) 0%,rgba(8,8,14,.62) 28%,rgba(8,8,14,.25) 46%,rgba(8,8,14,.35) 62%,rgba(8,8,14,.9) 100%)';
  const fg = mk(cov, 'abs', null); fg.dataset.deco = ''; place(fg, 0, 0, 1080, 1920); fg.style.transformOrigin = '540px 1000px';
  const F = "'Inter Display','Inter','Helvetica Neue',Arial,sans-serif";
  const br = mk(fg, 'abs', 'REFLEX<i style="width:17px;height:17px;border-radius:50%;background:#E5383B;display:inline-block"></i>IA'); br.style.cssText += `;left:50%;top:150px;transform:translateX(-50%);display:flex;align-items:center;gap:9px;height:80px;padding:0 40px;background:#fff;border-radius:999px;font:900 40px/1 ${F};letter-spacing:.02em;color:#0F1020;box-shadow:0 10px 30px rgba(0,0,0,.3)`;
  const tt = mk(fg, 'abs', 'Mes reels,<br>montés par<br><span style="display:inline-block;color:#0F1020;text-shadow:none;background:#FFD93B;padding:0 .12em;border-radius:.08em">Claude Code</span>');
  tt.style.cssText += `;left:20px;top:272px;width:1040px;text-align:center;font:900 136px/1.02 ${F};letter-spacing:-.045em;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.6)`;
  const hl = tt.querySelector('span');
  const R = [['r16', 30, 1090, -8, 20], ['r15', 375, 1040, 0, 30], ['r14', 720, 1090, 8, 25]].map(([k, x, y, r, f0]) => { const v = vid(fg, k, x, y, 330, 587, 34);
    v.el.style.boxShadow = '0 30px 70px rgba(0,0,0,.6)'; v.el.style.outline = '6px solid #fff'; if (!r) v.el.style.zIndex = 2; return { v, r, f0, x }; });
  const lg = mk(fg, 'abs', null); lg.dataset.deco = ''; place(lg, 430, 900, 220, 220); lg.style.cssText += ';border-radius:58px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 26px 60px rgba(0,0,0,.55);z-index:5';
  const li = img(lg, 'assets/logos/claude.png'); li.style.cssText += ';width:150px;height:150px';
  const orb = ORBIT.map(([k, dx, dy]) => { const d = mk(fg, 'abs', null); d.dataset.deco = ''; place(d, 540 - 66, 1010 - 66, 132, 132); d.style.cssText += ';border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 44px rgba(0,0,0,.5);z-index:6';
    const i = img(d, `assets/logos/${k}.png`); i.style.cssText += ';width:88px;height:88px;object-fit:contain'; return { d, dx, dy }; });
  const pl = mk(fg, 'abs', '5 étapes <b style="color:#E5A800">+</b> les outils'); pl.style.cssText += `;left:50%;top:1700px;transform:translateX(-50%);height:108px;padding:0 46px;border-radius:999px;background:#fff;color:#0F1020;display:flex;align-items:center;gap:16px;font:900 50px/1 ${F};letter-spacing:-.02em;white-space:nowrap;box-shadow:0 18px 40px rgba(0,0,0,.4);z-index:7`;
  /* scène suivante : les trois vrais reels qui tournent */
  const bg = mk(root, 'abs', null); bg.dataset.deco = ''; place(bg, 0, 0, 1080, 1920); bg.style.background = '#0B1433';
  const V = [['r16', 20, 560], ['r15', 375, 480], ['r13', 730, 560]].map(([k, x, y]) => ({ v: vid(root, k, x, y, 330, 587, 32), x, y }));
  const t0 = m.start, tZ = t0 + .15, tL = t0 + .2, tO = ORBIT.map((_, i) => t0 + .3 + i * .16), tP = t0 + .4, tH = t0 + .6, tB = t0 + .9, tCut = t0 + 1.9;
  ev('thump', tZ, { amp: .6 }); ev('pop', tL); tO.forEach((a, i) => { ev('pop', a, { amp: .6 }); ev('ding', a + .08, { f: 1046 + i * 150, amp: .5 }); }); ev('pop', tB, { amp: .5 });
  ev('whoosh', tCut - .25, { dur: .55 }); V.forEach((_, i) => ev('pop', tCut + .25 + i * .12));
  return t => {
    const z = io(P(t, tZ, tCut - tZ)), pu = P(t, tCut - .25, .45), punch = pu * pu;
    ph.style.transform = `scale(${1 + .18 * z + .5 * punch})`;
    fg.style.transform = `translate(0px,${-300 * punch}px) scale(${(1 + .08 * z) * (1 + 1.6 * punch)}) rotate(${-1.2 * z}deg)`;
    cov.style.opacity = 1 - P(t, tCut + .05, .25); cov.style.visibility = t > tCut + .35 ? 'hidden' : 'visible';
    const pl0 = P(t, tL, .5); lg.style.transform = `scale(${1 + .22 * Math.sin(Math.PI * pl0)}) rotate(${360 * eo(pl0)}deg)`;
    orb.forEach(({ d, dx, dy }, i) => { const p = P(t, tO[i], .5), e = eoBack(p), w = Math.sin(t * 2 + i) * 10 * p;
      d.style.opacity = p > 0 ? 1 : 0; d.style.transform = `translate(${dx * e + w}px,${dy * e - w}px) scale(${.3 + .7 * e}) rotate(${(1 - eo(p)) * -90}deg)`; });
    R.forEach(({ v, r, f0 }, i) => { const ps = P(t, tP, .6), e = eoBack(ps); v.set(Math.max(t, tP), tP - (f0 - 1) / 15 - .01);
      v.el.style.transform = `translate(${(i - 1) * 40 * e}px,${-30 * e - 120 * eo(P(t, tZ, .6)) + Math.sin(t * 2.4 + i) * 8 * ps}px) rotate(${r * (1 + .6 * e)}deg) scale(${1 + .04 * e})`; });
    const ph2 = P(t, tH, .5); hl.style.transform = `scale(${1 + .08 * Math.sin(Math.PI * ph2)}) rotate(${-2 * Math.sin(Math.PI * ph2)}deg)`;
    const pb = P(t, tB, .5); const pq = P(t, tZ, .45); pl.style.transform = `translateX(-50%) translateY(${-26 * Math.sin(Math.PI * pb) + 240 * pq * pq}px) scale(${1 + .06 * Math.sin(Math.PI * pb)})`; pl.style.opacity = 1 - pq;   /* la pastille sort : place aux sous-titres */
    bg.style.opacity = P(t, tCut, .3);
    V.forEach(({ v }, i) => { const q = P(t, tCut + .12 * i, .45); put(v.el, { y: (1 - eoBack(q)) * 300 + Math.sin(t * 1.4 + i) * 10 * q, r: (i - 1) * 4 * q, s: .7 + .3 * eoBack(q), op: cl(q * 3) }); v.set(t, tCut); }); };
});

/* ----- panneau Claude Code : la demande en français (bulle tapée), puis la réponse ----- */
function askPanel(root, prompt) {
  const c = card(root, 84, 540, 846, 980);
  logoAt(c, 'claude', 32, 28, 64);
  ui(c, 'Claude Code', 112, 28, 400, 64, 'font:900 44px/1 var(--font)');
  const sep = mk(c, 'abs', null); sep.dataset.deco = ''; place(sep, 0, 116, 846, 3); sep.style.background = LINE;
  const qb = ui(c, '', 120, 140, 696, 190, `align-items:flex-start;padding:26px 32px;border-radius:40px 40px 10px 40px;background:${SOFT};font:800 46px/1.25 var(--font)`);
  return { c, qb, full: prompt };
}
const typeBubble = (e, full, t, a, d = 1.1) => { const n = Math.round(full.length * cl((t - a) / d)); e.textContent = n ? full.slice(0, n) : ''; e.style.opacity = t >= a - .05 ? 1 : 0; };
const ansRow = (c, y, h, bg = SOFT) => { const r = mk(c, 'abs', null); r.dataset.deco = ''; place(r, 36, y, 774, h); r.style.cssText += `;border-radius:28px;background:${bg}`; return r; };

/* ----- 1 — le problème : sujet, faits, script, montage… des heures ; puis « tu demandes, avec tes mots » ----- */
const PIECES = [['Sujet', 'sujet', '#6C5CE7', '<circle cx="21" cy="21" r="11" fill="none" stroke="#fff" stroke-width="5"/><path d="M29 29l9 9" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'],
  ['Faits', 'faits', '#3B8BD4', '<path d="M11 25l9 9 17-19" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'],
  ['Script', 'script', '#E84393', '<path d="M12 12h24M12 21h24M12 30h16" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'],
  ['Montage', 'montage', '#19A974', '<rect x="8" y="12" width="32" height="24" rx="5" fill="none" stroke="#fff" stroke-width="4.5"/><path d="M21 18v12l9-6z" fill="#fff"/>']];
scene('probleme', ['Un reel qui marche', 'Avec tes mots', 'Sujet', 'Faits', 'Script', 'Montage', 'Des heures'], (root, m) => {
  const s2 = S(m, 's2'), s3 = S(m, 's3');
  const tP = PIECES.map(p => wt(s2, p[1]) - .1), tH = wt(s2, 'heures') - .2, tA = s3.start - .1;
  const lab = swap(root, 'lbl', [{ html: 'Un reel qui marche', a: s2.start }, { html: 'Avec tes mots', a: tA }], 84, LAB_Y, 846, LAB_H);
  const tiles = PIECES.map(([n, , col, path], i) => { const c = card(root, 84 + (i % 2) * 433, 470 + Math.floor(i / 2) * 400, 413, 370);
    const ic = mk(c, 'abs', `<svg viewBox="0 0 48 48" width="100%" height="100%">${path}</svg>`); ic.dataset.deco = ''; place(ic, 121, 50, 170, 170); ic.style.cssText += `;border-radius:46px;background:${col};padding:26px`;
    ui(c, n, 20, 250, 373, 80, 'justify-content:center;font:900 58px/1 var(--font)'); return c; });
  const clock = mk(root, 'abs', '<svg viewBox="0 0 48 48" width="100%" height="100%"><circle cx="24" cy="24" r="19" fill="#fff" stroke="#E5383B" stroke-width="4"/><path d="M24 12v13l8 5" stroke="#E5383B" stroke-width="4.5" fill="none" stroke-linecap="round"/></svg>'); clock.dataset.deco = ''; place(clock, 390, 1290, 300, 300);
  const hrs = pill(root, 'Des heures', 340, 1290, 400, 110, 'var(--red)', 56); hrs.style.color = '#fff';
  /* « avec tes mots » : une bulle en français vers Claude Code */
  const p = card(root, 84, 520, 846, 900);
  const lg = mk(p, 'abs', null); lg.dataset.deco = ''; place(lg, 313, 60, 220, 220); lg.style.cssText += `;border-radius:58px;background:${SOFT}`; logoAt(lg, 'claude', 35, 35, 150);
  const fr = ui(p, '« Trouve-moi un sujet qui marche, et fais-en un reel. »', 60, 340, 726, 300, 'justify-content:center;text-align:center;padding:30px;border-radius:40px;background:' + SOFT + ';font:900 56px/1.2 var(--font)');
  const zero = pill(p, 'Zéro code', 263, 700, 320, 100, 'var(--yellow)', 52);
  ev('pop', s2.start); tP.forEach((a, i) => { ev('pop', a); ev('ding', a + .1, { f: 1046 + i * 130 }); }); ev('thump', tH, { amp: .7 }); ev('whoosh', tA, { dur: .5 }); ev('pop', tA + .6); ev('ding', tA + 1.4, { f: 1568 });
  return t => { lab(t);
    const out = P(t, tA - .1, .35), hide = out >= 1;
    tiles.forEach((c, i) => { const q = P(t, tP[i], .4); put(c, { y: (1 - eoBack(q)) * 140 + Math.sin(t * 1.6 + i) * 6 * q + (t > tH ? Math.sin(t * 38 + i) * 5 * (1 - P(t, tH + .6, .4)) : 0), r: (1 - eo(q)) * (i % 2 ? 8 : -8), s: (.8 + .2 * eoBack(q)) * (1 - .25 * eo(out)), op: cl(q * 3) * (1 - out) }); c.style.visibility = hide ? 'hidden' : 'visible'; });
    const pc = P(t, tH, .4); put(hrs, { s: .4 + .6 * eoBack(pc), op: cl(pc * 3) * (1 - out) }); hrs.style.visibility = hide || t < tH ? 'hidden' : 'visible';
    put(clock, { op: 0 }); clock.style.visibility = 'hidden';
    const pp = P(t, tA, .45); put(p, { y: (1 - eoBack(pp)) * 220 + Math.sin(t * 1.3) * 6 * pp, s: .94 + .06 * eoBack(pp), op: cl(pp * 3) }); p.style.visibility = t < tA ? 'hidden' : 'visible';
    pop(fr, t, tA + .5, 50); pop(zero, t, tA + 1.3, 40); };
});

/* ===== v3 (retour de Hari : « montre l'outil en train d'opérer ») : chaque étape = la demande en français + l'écran qui travaille.
   Captures réelles du 30/11/2026 : recherche YouTube « claude code video editing », claude.com/pricing. Écrans de script et de montage : reconstitutions, signalées. ===== */
const SPIN = '<svg viewBox="0 0 40 40" width="100%" height="100%"><circle cx="20" cy="20" r="15" fill="none" stroke="#E4E2EE" stroke-width="6"/><path d="M20 5a15 15 0 0 1 15 15" fill="none" stroke="#6C5CE7" stroke-width="6" stroke-linecap="round"/></svg>';
/* barre Claude Code : la demande tapée + l'état (sablier qui tourne → coche verte) */
function ccBar(root, prompt) {
  prompt = prompt.replace(/« /g, '«\u00a0').replace(/ »/g, '\u00a0»');
  const c = card(root, 84, 530, 846, 250);
  logoAt(c, 'claude', 30, 24, 60);
  ui(c, 'Claude Code', 104, 22, 330, 64, 'font:900 40px/1 var(--font)');
  const sp = mk(c, 'abs', SPIN); sp.dataset.deco = ''; place(sp, 450, 34, 42, 42);
  const ok = mk(c, 'abs', ICON.check()); ok.dataset.deco = ''; place(ok, 450, 34, 42, 42); ok.style.cssText += ';border-radius:50%;background:var(--green);padding:7px';
  const stx = ui(c, '', 506, 22, 318, 64, `font:800 31px/1 var(--font);color:${MUTED};white-space:nowrap`);
  const qb = ui(c, '', 30, 104, 786, 124, `padding:0 28px;border-radius:30px 30px 8px 30px;background:${SOFT};font:800 38px/1.22 var(--font)`);
  return { c, upd(t, tQ, dQ, steps) {
    typeBubble(qb, prompt, t, tQ, dQ);
    let cur = null; steps.forEach(s => { if (t >= s[0]) cur = s; });
    stx.textContent = cur ? cur[1] : ''; stx.style.color = cur && cur[2] ? '#0E7A50' : MUTED;
    sp.style.opacity = cur && !cur[2] ? 1 : 0; sp.style.transform = `rotate(${t * 420}deg)`;
    const po = cur && cur[2] ? P(t, cur[0], .3) : 0; ok.style.opacity = po > 0 ? 1 : 0; ok.style.transform = `scale(${.4 + .6 * eoBack(po)})`;
  } };
}
/* fenêtre (navigateur ou logiciel) : barre avec onglets, zone d'affichage */
function win(root, x, y, w, h, tabs, tag) {
  const wd = mk(root, 'abs', null); wd.dataset.deco = ''; place(wd, x, y, w, h); wd.style.cssText += ';background:#fff;border-radius:30px;box-shadow:0 22px 60px rgba(20,15,50,.22);overflow:hidden';
  const bar = mk(wd, 'abs', null); bar.dataset.deco = ''; place(bar, 0, 0, w, 70); bar.style.background = '#ECEAF3';
  const dd = mk(bar, 'abs', '<i></i><i></i><i></i>'); dd.dataset.deco = ''; place(dd, 26, 25, 100, 22); dd.style.cssText += ';display:flex;gap:12px';
  ['#FF5F57', '#FEBC2E', '#28C840'].forEach((c, i) => dd.children[i].style.cssText = `width:20px;height:20px;border-radius:50%;background:${c};display:block`);
  const tabEls = tabs.map((n, i) => ui(bar, n, 128 + i * 236, 12, 226, 58, `justify-content:center;border-radius:18px 18px 0 0;font:800 26px/1 var(--font);white-space:nowrap;background:${i ? '#DCD9E6' : '#fff'};color:${i ? MUTED : INK}`));
  if (tag) pill(bar, tag, w - 26 - 250, 14, 250, 44, 'var(--yellow)', 25);
  const view = mk(wd, 'abs', null); view.dataset.deco = ''; place(view, 0, 70, w, h - 70); view.style.cssText += ';overflow:hidden;background:#fff';
  return { wd, bar, view, tabEls };
}
/* capture réelle dans la fenêtre : caméra (x, y = coin haut-gauche en pixels de la capture, z = zoom), chargement en squelette */
function shot(view, src, W, H) {
  const sk = mk(view, 'abs', [0, 1, 2, 3].map(i => `<i style="position:absolute;left:30px;top:${40 + i * 150}px;width:300px;height:120px;border-radius:16px;background:#EEEDF3;display:block"></i><i style="position:absolute;left:360px;top:${52 + i * 150}px;width:420px;height:26px;border-radius:13px;background:#EEEDF3;display:block"></i><i style="position:absolute;left:360px;top:${96 + i * 150}px;width:260px;height:22px;border-radius:11px;background:#F2F1F6;display:block"></i>`).join('')); sk.dataset.deco = ''; place(sk, 0, 0, 846, 700);
  const inner = mk(view, 'abs', null); inner.dataset.deco = ''; place(inner, 0, 0, W, H); inner.style.transformOrigin = '0 0';
  const im = img(inner, src); im.style.cssText += `;position:absolute;left:0;top:0;width:${W}px;height:${H}px`;
  const camAt2 = (k, t) => { if (t <= k[0].t) return k[0]; for (let i = 0; i < k.length - 1; i++) { const a = k[i], b = k[i + 1]; if (t < b.t) { const p = io(P(t, a.t, b.t - a.t)); return { x: lerp(a.x, b.x, p), y: lerp(a.y, b.y, p), z: lerp(a.z, b.z, p) }; } } return k[k.length - 1]; };
  return { inner, cam: camAt2, upd(t, tLoad, keys) { const c = camAt2(keys, t); inner.style.transform = `scale(${c.z}) translate(${-c.x}px,${-c.y}px)`; const p = P(t, tLoad, .3); inner.style.opacity = p; sk.style.opacity = 1 - p; return c; } };
}
/* surlignage dans la capture (coordonnées de la capture) */
const mark = (inner, x, y, w, h, col = 'var(--yellow)') => { const e = mk(inner, 'abs', null); e.dataset.deco = ''; place(e, x, y, w, h); e.style.cssText += `;border:7px solid ${col};border-radius:18px;background:rgba(255,217,59,.16);box-shadow:0 0 0 6px rgba(255,255,255,.7)`; return e; };
const markUpd = (e, t, a) => { const p = P(t, a, .35); e.style.opacity = cl(p * 3); e.style.transform = `scale(${1.15 - .15 * eoBack(p)})`; };
const tick = (inner, x, y, d = 52) => { const e = mk(inner, 'abs', ICON.check()); e.dataset.deco = ''; place(e, x, y, d, d); e.style.cssText += `;border-radius:50%;background:var(--green);padding:${d * .16}px;box-shadow:0 6px 16px rgba(25,169,116,.35)`; return e; };
const winIn = (w, t, a, out = 1e9) => { const p = P(t, a, .45), q = P(t, out, .35); put(w, { y: (1 - eoBack(p)) * 200 - 40 * eo(q), s: (.94 + .06 * eoBack(p)) * (1 - .06 * eo(q)), op: cl(p * 3) * (1 - q) }); w.style.visibility = q >= 1 || p <= 0 ? 'hidden' : 'visible'; };
const tabsUpd = (tabEls, t, times) => tabEls.forEach((e, i) => { const p = P(t, times[i], .3); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${(1 - eo(p)) * 40}px)`; });
const ticks = (a, n, f = 2500) => { for (let k = 0; k < n; k++) ev('tick', a + k * .1, { f: f + (k % 4) * 70, amp: .28 }); };

/* ----- 2 — étape 1 : le sujet. La vraie recherche YouTube défile, Claude repère, puis les vidéos qui surperforment (vrais chiffres du 30/11/2026) ----- */
const VQ = [['Instagram', '#D6246E', 'Editing Reels with Claude Code…', '153 K vues', 403], ['TikTok', '#111', 'AI video editor in Claude Code…', '1,3 M vues', 1069], ['TikTok', '#111', 'How Claude edits my videos', '417 K vues', 158]];
scene('sujet', ['Le sujet', '1', '2', '3', '4', '5', 'Claude Code'], (root, m) => {
  const s4 = S(m, 's4');
  const lab = swap(root, 'lbl', [{ html: 'Le sujet', a: s4.start }], 84, LAB_Y, 846, LAB_H); const st = stepper(root, 1);
  const cc = ccBar(root, '« Cherche les tendances, les concurrents, les vidéos qui surperforment. »');
  const W = win(root, 84, 810, 846, 730, ['YouTube', 'Instagram', 'TikTok']);
  const Z = .95, sh = shot(W.view, 'assets/shots/youtube-search.jpg', 1280, 2400);
  const tQ = wt(s4, 'cherche') - .05, tL = tQ + .35, tCo = wt(s4, 'concurrents') - .1, tV = wt(s4, 'videos') - .1, tR = wt(s4, 'ramene') - .1, tB = wt(s4, 'bien') - .1;
  const keys = [{ t: tL, x: 70, y: 0, z: Z }, { t: tL + .9, x: 70, y: 0, z: Z }, { t: tCo + .3, x: 70, y: 980, z: Z }, { t: tV + .2, x: 70, y: 980, z: Z }, { t: tV + .9, x: 70, y: 1440, z: Z }];
  const M = [mark(sh.inner, 92, 106, 1170, 296), mark(sh.inner, 92, 1050, 1170, 424), mark(sh.inner, 92, 1504, 1170, 300)], tM = [tL + .5, tCo + .4, tV + 1.0];
  const S2 = (ox, oy, k) => ({ x: 84 + (ox - k.x) * k.z, y: 880 + (oy - k.y) * k.z });
  const k0 = keys[0], k2 = keys[2], k4 = keys[4];
  const cur = makeCursor(root, [{ t: tQ - .4, x: 820, y: 1400 }, { t: tQ + .2, ...S2(890, 30, k0) }, { t: tL + .5, ...S2(345, 250, k0) }, { t: tCo + .5, ...S2(560, 1250, k2) }, { t: tV + .95, ...S2(345, 1650, k4) }]);
  const clk = makeClicks(root, cur, [tQ + .25, tV + 1.05]);
  /* panneau : les vidéos qui surperforment (vidIQ, 30/11/2026) */
  const pn = card(root, 84, 900, 846, 640);
  ui(pn, 'Vidéos qui surperforment', 30, 26, 786, 60, 'font:900 42px/1 var(--font)');
  const rows = VQ.map(([pf, pc, ti, v, x], i) => { const r = ansRow(pn, 104 + i * 176, 160);
    pill(r, pf, 20, 16, 160, 46, pc, 25).style.color = '#fff';
    ui(r, ti, 196, 10, 560, 58, 'font:800 32px/1 var(--font);white-space:nowrap;overflow:hidden');
    ui(r, v, 20, 84, 230, 60, `font:800 33px/1 var(--font);color:${MUTED};white-space:nowrap`);
    const base = mk(r, 'abs', null); base.dataset.deco = ''; place(base, 250, 104, 330, 22); base.style.cssText += ';border-radius:11px;background:#E2E0EA';
    const bar = mk(r, 'abs', null); bar.dataset.deco = ''; place(bar, 250, 104, 330, 22); bar.style.cssText += ';border-radius:11px;background:var(--green);transform-origin:0 50%';
    const mu = ui(r, '', 590, 76, 170, 76, 'justify-content:flex-end;font:900 56px/1 var(--font);color:#0E7A50;white-space:nowrap');
    return { r, bar, mu, x }; });
  const tP = tR - .1, tRow = rows.map((_, i) => tP + .25 + i * .3);
  ev('whoosh', s4.start, { dur: .4 }); ticks(tQ, 16); ev('pop', tQ + .25); ev('whoosh', tL, { dur: .3 }); ev('whoosh', keys[1].t, { dur: .6 }); ev('whoosh', tV + .2, { dur: .5 });
  tM.forEach((a, i) => ev('ding', a, { f: 1046 + i * 160, amp: .6 })); ev('pop', tV + 1.05); ev('whoosh', tP, { dur: .45 }); tRow.forEach((a, i) => { ev('pop', a); ev('ding', a + .45, { f: 1318 + i * 150 }); });
  return t => { lab(t); st(t, s4.start + .2); pop(cc.c, t, s4.start, 160); cc.upd(t, tQ, 3.4, [[tQ + .1, 'Recherche en cours', 0], [tR, '3 vidéos trouvées', 1]]);
    winIn(W.wd, t, s4.start + .3, tP); tabsUpd(W.tabEls, t, [tL - .1, tCo, tCo + .25]);
    sh.upd(t, tL, keys); M.forEach((e, i) => markUpd(e, t, tM[i]));
    cur.upd(t, t < tP - .1 ? 1 : 0); clk(t);
    const pp = P(t, tP, .45); put(pn, { y: (1 - eoBack(pp)) * 260 + Math.sin(t * 1.3) * 5 * pp, s: .94 + .06 * eoBack(pp), op: cl(pp * 3) }); pn.style.visibility = t < tP ? 'hidden' : 'visible';
    rows.forEach(({ r, bar, mu, x }, i) => { const p = P(t, tRow[i], .4); put(r, { x: (1 - eoBack(p)) * 160, op: cl(p * 3) });
      const g = eo(P(t, tRow[i] + .2, .8)); bar.style.transform = `scaleX(${.06 + .94 * g * Math.min(1, x / 1069 * 1.6)})`; mu.textContent = p > 0 ? Math.round(x * g) + '×' : ''; }); };
});

/* ----- 3 — étape 2 : le fond. La vraie page claude.com/pricing, lue et surlignée ; puis le verdict ----- */
const SRCS = [['claude.com', 'Claude Code inclus dès Pro', 1], ['claude.com', '20 $ par mois, ou 17 $ à l\'année', 1], ['ai.google.dev', 'Voix payée à l\'usage', 1], ['Chiffre non confirmé', 'Écarté', 0]];
scene('fond', ['Le fond', '1', '2', '3', '4', '5', 'Claude Code'], (root, m) => {
  const s5 = S(m, 's5');
  const lab = swap(root, 'lbl', [{ html: 'Le fond', a: s5.start }], 84, LAB_Y, 846, LAB_H); const st = stepper(root, 2);
  const cc = ccBar(root, '« Vérifie chaque fait sur les sites officiels. »');
  const W = win(root, 84, 810, 846, 730, ['claude.com', 'ai.google.dev']);
  const Z = 846 / 1280, sh = shot(W.view, 'assets/shots/claude-pricing.jpg', 1280, 2400);
  const tQ = wt(s5, 'verifie') - .05, tL = tQ + .9, tLi = wt(s5, 'lit') - .1, tX = wt(s5, 'ecarte') - .1;
  const tH1 = tLi + .1, tH2 = tLi + .75;
  const KZ = { t: tLi - .2, x: 230, y: 610, z: 1.3 }, KZ2 = { t: tH2 - .15, x: 230, y: 880, z: 1.3 };
  const keys = [{ t: tL, x: 0, y: 0, z: Z }, { t: tL + .5, x: 0, y: 0, z: Z }, KZ, { t: tH1 + .25, x: 230, y: 610, z: 1.3 }, KZ2];
  const H1 = mark(sh.inner, 378, 746, 230, 54), H2 = mark(sh.inner, 378, 1258, 160, 46), T1 = tick(sh.inner, 618, 747), T2 = tick(sh.inner, 548, 1255, 50);
  const S2 = (ox, oy, k) => ({ x: 84 + (ox - k.x) * k.z, y: 880 + (oy - k.y) * k.z });
  const cur = makeCursor(root, [{ t: tL - .2, x: 820, y: 1420 }, { t: KZ.t, x: 760, y: 1300 }, { t: tH1, ...S2(560, 790, KZ) }, { t: tH2, ...S2(520, 1290, KZ2) }]);
  /* verdict */
  const vd = card(root, 84, 810, 846, 730);
  const rows = SRCS.map(([d, f, ok], i) => { const r = ansRow(vd, 30 + i * 172, 156, ok ? SOFT : 'rgba(229,56,59,.10)');
    const ic = mk(r, 'abs', ok ? ICON.check() : '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M14 14l20 20M34 14L14 34" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>'); ic.dataset.deco = ''; place(ic, 22, 38, 80, 80); ic.style.cssText += `;border-radius:50%;background:${ok ? 'var(--green)' : 'var(--red)'};padding:14px`;
    ui(r, d, 124, 16, 630, 54, `font:800 33px/1 var(--font);color:${MUTED}`); ui(r, f, 124, 74, 640, 64, `font:900 42px/1 var(--font);color:${ok ? INK : '#C62828'};white-space:nowrap`); return r; });
  const tRow = [tX + .15, tX + .4, tX + .65, tX + 1.0];
  ev('whoosh', s5.start, { dur: .4 }); ticks(tQ, 12); [tQ + .1, tQ + .35].forEach(a => ev('pop', a, { amp: .5 })); ev('whoosh', tL + .5, { dur: .7 });
  ev('ding', tH1, { f: 1318 }); ev('ding', tH2, { f: 1568 }); ev('whoosh', tX, { dur: .45 }); tRow.forEach((a, i) => i < 3 ? ev('pop', a) : ev('thump', a, { amp: .6 }));
  return t => { lab(t); st(t, s5.start + .2); pop(cc.c, t, s5.start, 160); cc.upd(t, tQ, 1.7, [[tQ + .1, 'Lecture des sources', 0], [tX, 'Sources vérifiées', 1]]);
    winIn(W.wd, t, s5.start + .3, tX); tabsUpd(W.tabEls, t, [tQ + .1, tQ + .35]);
    sh.upd(t, tL, keys); markUpd(H1, t, tH1); markUpd(H2, t, tH2); [[T1, tH1], [T2, tH2]].forEach(([e, a]) => { const p = P(t, a + .2, .3); e.style.opacity = p > 0 ? 1 : 0; e.style.transform = `scale(${.3 + .7 * eoBack(p)})`; });
    cur.upd(t, t < tX - .1 ? 1 : 0);
    const pv = P(t, tX, .45); put(vd, { y: (1 - eoBack(pv)) * 220, s: .94 + .06 * eoBack(pv), op: cl(pv * 3) }); vd.style.visibility = t < tX ? 'hidden' : 'visible';
    rows.forEach((r, i) => { const p = P(t, tRow[i], .35); put(r, { x: (1 - eoBack(p)) * 160 + (i === 3 && t > tRow[3] + .3 ? Math.sin(t * 40) * 6 * (1 - P(t, tRow[3] + .3, .5)) : 0), op: cl(p * 3) * (i === 3 ? 1 - .4 * P(t, tRow[3] + .8, .4) : 1) }); }); };
});

/* ----- 4 — étape 3 : le script s'écrit en direct, en 4 temps (vraies répliques du reel n°16 ; écran reconstitué) ----- */
const SCR = [['Problème', 'Ton texte a l\'air écrit par une IA ? Tes lecteurs le voient tout de suite.', '#E5383B', 'probleme'], ['Contexte', 'Les contributeurs de Wikipédia en ont même fait la liste.', '#3B8BD4', 'contexte'],
  ['Solution', 'Colle ton texte dans ChatGPT. Ajoute ces règles.', '#19A974', 'solution'], ['Appel à l\'action', 'Abonne-toi pour mieux utiliser l\'IA, te faciliter la vie…', '#6C5CE7', 'appel']];
const CARET = '<span style="display:inline-block;width:4px;height:1em;margin-left:3px;vertical-align:-.12em;background:#6C5CE7"></span>';
scene('script', ['Le script', '1', '2', '3', '4', '5', 'Claude Code'], (root, m) => {
  const s6 = S(m, 's6');
  const lab = swap(root, 'lbl', [{ html: 'Le script', a: s6.start }], 84, LAB_Y, 846, LAB_H); const st = stepper(root, 3);
  const cc = ccBar(root, '« Écris-le en 4 temps : problème, contexte, solution, appel à l\'action. »');
  const W = win(root, 84, 810, 846, 730, ['script-reel.md'], 'Reconstitution');
  const secs = SCR.map(([k, l, col], i) => { const y = 22 + i * 160;
    const b = mk(W.view, 'abs', null); b.dataset.deco = ''; place(b, 30, y + 4, 10, 140); b.style.cssText += `;border-radius:5px;background:${col};transform-origin:50% 0`;
    const h = ui(W.view, k, 60, y, 740, 46, `font:900 32px/1 var(--font);color:${col}`);
    const ln = ui(W.view, '', 60, y + 50, 756, 96, 'align-items:flex-start;font:700 36px/1.3 var(--font)'); return { b, h, ln, l }; });
  const tQ = wt(s6, 'ecris') - .05, tK = SCR.map(s => wt(s6, s[3]) - .1);
  ev('whoosh', s6.start, { dur: .4 }); ticks(tQ, 14); tK.forEach((a, i) => { ev('pop', a); ticks(a + .15, 6, 2900); });
  return t => { lab(t); st(t, s6.start + .2); pop(cc.c, t, s6.start, 160); cc.upd(t, tQ, 1.5, [[tQ + .1, 'Écriture du script', 0], [tK[3] + .9, 'Script prêt', 1]]);
    winIn(W.wd, t, s6.start + .3);
    secs.forEach(({ b, h, ln, l }, i) => { const a = tK[i], p = P(t, a, .3); h.style.opacity = cl(p * 3); h.style.transform = `translateX(${(1 - eo(p)) * 30}px)`; b.style.transform = `scaleY(${eo(P(t, a, .5))})`;
      const n = Math.round(l.length * cl((t - a - .1) / .75)), typing = t >= a && (i === 3 ? t < a + 1.6 : t < tK[i + 1]);
      ln.innerHTML = l.slice(0, n) + (typing && Math.floor(t * 4) % 2 === 0 ? CARET : ''); }); };
});

/* ----- 5 — étape 4 : le montage. Écran reconstitué : la voix, les animations et les sons se posent sur la timeline, le rendu avance, le reel sort ----- */
scene('montage', ['Le montage', '1', '2', '3', '4', '5', 'Claude Code'], (root, m) => {
  const s7 = S(m, 's7');
  const lab = swap(root, 'lbl', [{ html: 'Le montage', a: s7.start }], 84, LAB_Y, 846, LAB_H); const st = stepper(root, 4);
  const cc = ccBar(root, '« Monte la vidéo, avec la voix, les animations et les sons. »');
  const W = win(root, 84, 810, 846, 730, ['montage'], 'Reconstitution');
  const v = W.view;
  /* aperçu 9:16 + rendu */
  const pv = mk(v, 'abs', null); pv.dataset.deco = ''; place(pv, 448, 24, 200, 356); pv.style.cssText += ';border-radius:18px;overflow:hidden;background:#0B1230;box-shadow:0 10px 30px rgba(20,15,50,.25)';
  const pim = img(pv, 'assets/frames/f01.jpg'); pim.style.cssText += ';display:block;width:100%;height:100%;object-fit:cover'; let pcur = 'assets/frames/f01.jpg';
  ui(v, 'Rendu', 40, 70, 360, 50, `font:800 34px/1 var(--font);color:${MUTED}`);
  const pct = ui(v, '0 %', 40, 130, 360, 110, 'font:900 96px/1 var(--font);letter-spacing:-.04em');
  const pb0 = mk(v, 'abs', null); pb0.dataset.deco = ''; place(pb0, 40, 270, 360, 22); pb0.style.cssText += ';border-radius:11px;background:#E2E0EA';
  const pb = mk(v, 'abs', null); pb.dataset.deco = ''; place(pb, 40, 270, 360, 22); pb.style.cssText += ';border-radius:11px;background:var(--violet);transform-origin:0 50%';
  const fmt = ui(v, '9:16', 680, 170, 140, 50, `font:800 32px/1 var(--font);color:${MUTED}`);
  /* timeline : 3 pistes */
  const TR = [['Voix', '#E84393', 'voix'], ['Animations', '#6C5CE7', 'animations'], ['Sons', '#19A974', 'sons']];
  const lanes = TR.map(([n, col], i) => { const y = 420 + i * 82; ui(v, n, 30, y, 200, 66, `font:900 30px/1 var(--font);color:${col}`);
    const ln = mk(v, 'abs', null); ln.dataset.deco = ''; place(ln, 236, y, 580, 66); ln.style.cssText += `;border-radius:14px;background:${SOFT};overflow:hidden`; return ln; });
  const wv = mk(lanes[0], 'abs', null); wv.dataset.deco = ''; place(wv, 0, 0, 580, 66); wv.style.cssText += ';overflow:hidden;transform-origin:0 50%';
  const wi = img(wv, 'assets/wave.png'); wi.style.cssText += ';position:absolute;left:0;top:3px;width:580px;height:60px;opacity:.9';
  const th = [1, 2, 3, 4, 5, 6].map(i => { const d = mk(lanes[1], 'abs', null); d.dataset.deco = ''; place(d, 6 + (i - 1) * 96, 5, 90, 56); d.style.cssText += ';border-radius:10px;overflow:hidden';
    const im = img(d, `assets/frames/f${String(i * 2 - 1).padStart(2, '0')}.jpg`); im.style.cssText += ';display:block;width:100%;height:100%;object-fit:cover'; return d; });
  const SX = [30, 92, 150, 205, 262, 318, 380, 432, 490, 540];
  const sn = SX.map((x, i) => { const d = mk(lanes[2], 'abs', null); d.dataset.deco = ''; place(d, x, 17, 32, 32); d.style.cssText += `;border-radius:${i % 3 ? '50%' : '8px'};background:${['#19A974', '#F2994A', '#3B8BD4'][i % 3]}`; return d; });
  const ph = mk(v, 'abs', null); ph.dataset.deco = ''; place(ph, 236, 408, 5, 250); ph.style.cssText += ';background:#E5383B;border-radius:3px';
  const out = vid(root, 'r16', 330, 800, 420, 747, 34);
  const tQ = wt(s7, 'monte') - .05, tT = TR.map(x => wt(s7, x[2]) - .1), tS = wt(s7, 'sort') - .55, tPh = tT[2] + .3;
  ev('whoosh', s7.start, { dur: .4 }); ticks(tQ, 14); ev('whoosh', tT[0], { dur: .5 }); th.forEach((_, i) => ev('pop', tT[1] + i * .08, { amp: .5 })); sn.forEach((_, i) => ev('tick', tT[2] + i * .05, { f: 1800 + i * 90, amp: .4 }));
  ev('ding', tS - .1, { f: 1568 }); ev('whoosh', tS, { dur: .5 }); ev('pop', tS + .2);
  return t => { lab(t); st(t, s7.start + .2); pop(cc.c, t, s7.start, 160); cc.upd(t, tQ, 1.8, [[tQ + .1, 'Montage en cours', 0], [tS - .1, 'Reel prêt', 1]]);
    winIn(W.wd, t, s7.start + .3);
    const pr = eo(P(t, tQ + .2, tS - .1 - (tQ + .2))); pct.textContent = Math.round(pr * 100) + ' %'; pb.style.transform = `scaleX(${pr})`;
    wv.style.transform = `scaleX(${eo(P(t, tT[0], .8))})`;
    th.forEach((d, i) => { const p = P(t, tT[1] + i * .08, .3); put(d, { y: (1 - eoBack(p)) * 30, s: .6 + .4 * eoBack(p), op: cl(p * 3) }); });
    sn.forEach((d, i) => { const p = P(t, tT[2] + i * .05, .25); d.style.opacity = cl(p * 3); d.style.transform = `scale(${.3 + .7 * eoBack(p)})`; });
    const pp = P(t, tPh, tS - tPh); ph.style.transform = `translateX(${pp * 575}px)`;
    const fi = 1 + Math.min(11, Math.floor(cl((t - tQ) / (tS - tQ)) * 12)); const src = `assets/frames/f${String(fi).padStart(2, '0')}.jpg`; if (src !== pcur) { pcur = src; pim.src = src; PEND.push(pim.decode().catch(() => {})); }
    const po = P(t, tS, .5); put(out.el, { y: (1 - eoBack(po)) * 320 + Math.sin(t * 1.4) * 6 * po, s: .55 + .45 * eoBack(po), op: cl(po * 3) }); out.set(t, tS); out.el.style.visibility = t < tS ? 'hidden' : 'visible';
    W.wd.style.filter = po > 0 ? `blur(${4 * po}px)` : 'none'; };
});

/* ----- 6 — étape 5 : la retouche en une phrase (vraie demande de Hari → vrai résultat, reel n°14) ----- */
scene('retouche', ['La retouche', '1', '2', '3', '4', '5', 'Claude Code', 'Vraie demande'], (root, m) => {
  const s8 = S(m, 's8');
  const lab = swap(root, 'lbl', [{ html: 'La retouche', a: s8.start }], 84, LAB_Y, 846, LAB_H); const st = stepper(root, 5);
  const cc = ccBar(root, '« Garde la partie usages et métiers. »');
  const tag = pill(root, 'Vraie demande', 630, 806, 300, 60, 'var(--yellow)', 30);
  const after = vid(root, 'r14', 300, 890, 480, 650, 30);
  const tQ = s8.start + .3, tC = wt(s8, 'resultat') - .1;
  ev('whoosh', s8.start, { dur: .4 }); ticks(tQ, 10); ev('pop', tQ + 1.1); ev('whoosh', tC, { dur: .5 }); ev('ding', tC + .4, { f: 1568 });
  return t => { lab(t); st(t, s8.start + .2); pop(cc.c, t, s8.start, 140); cc.upd(t, tQ, 1.0, [[tQ + .1, 'Modification', 0], [tC + .2, 'C\'est corrigé', 1]]); pop(tag, t, tQ + 1.1, 30);
    const pa = P(t, tC, .5); put(after.el, { y: (1 - eoBack(pa)) * 260 + Math.sin(t * 1.4) * 6 * pa, s: .7 + .3 * eoBack(pa), op: cl(pa * 3) }); after.set(t, tC); after.el.style.visibility = t < tC ? 'hidden' : 'visible'; };
});

/* ----- 7 — les outils et ce qu'ils coûtent (vérifié : claude.com/pricing, ai.google.dev/pricing) ----- */
const OUT = [['Claude Code', 'inclus dès Pro · 20 $ / mois', 'claude', null], ['Voix (API Gemini)', 'payée à l\'usage', null, '#E84393'], ['Animation, texte, effets', 'une page web · gratuit', null, '#6C5CE7'],
  ['Images', 'photos libres, logos open source', null, '#3B8BD4'], ['Son et vidéo', 'FFmpeg · gratuit', null, '#19A974']];
scene('outils', ['Les outils', ...OUT.map(o => o[0]), ...OUT.map(o => o[1])], (root, m) => {
  const s11 = S(m, 's11');
  const lab = swap(root, 'lbl', [{ html: 'Les outils', a: s11.start }], 84, LAB_Y, 846, LAB_H);
  const keys = ['claude', 'voix', 'animation', 'images', 'ffmpeg'];
  const rows = OUT.map(([n, d, logo, col], i) => { const c = card(root, 84, 450 + i * 214, 846, 190);
    if (logo) { const b = mk(c, 'abs', null); b.dataset.deco = ''; place(b, 26, 35, 120, 120); b.style.cssText += `;border-radius:30px;background:${SOFT}`; logoAt(b, logo, 18, 18, 84); }
    else { const b = mk(c, 'abs', null); b.dataset.deco = ''; place(b, 26, 35, 120, 120); b.style.cssText += `;border-radius:30px;background:${col}`; }
    ui(c, n, 176, 24, 650, 76, 'font:900 52px/1 var(--font)'); ui(c, d, 176, 108, 650, 60, `font:800 39px/1 var(--font);color:${i ? '#0E7A50' : 'var(--violet)'};white-space:nowrap`); return c; });
  const tR = keys.map(k => wt(s11, k) - .15);
  ev('whoosh', s11.start, { dur: .4 }); tR.forEach((a, i) => { ev('pop', a); ev('ding', a + .1, { f: 1046 + i * 120, amp: .6 }); });
  return t => { lab(t); rows.forEach((c, i) => pop(c, t, tR[i], 120)); };
});

/* ----- 8 — résultat : le mur des 16 vrais reels, puis deux reels en grand, puis une demande réelle et son résultat ----- */
scene('resultat', ['Le résultat', '16 reels en 5 jours'], (root, m) => {
  const s9 = S(m, 's9');
  const lab = swap(root, 'lbl', [{ html: 'Le résultat', a: s9.start }], 84, LAB_Y, 846, LAB_H);
  const clip = mk(root, 'abs', null); clip.dataset.deco = ''; place(clip, 84, 450, 846, 1080); clip.style.overflow = 'hidden'; clip.style.borderRadius = '24px';
  const wall = mk(clip, 'abs', null); wall.dataset.deco = ''; place(wall, 0, 0, 846, 1500);
  const W = [...Array(16)].map((_, i) => picture(wall, `assets/covers/c${16 - i}.jpg`, (i % 4) * 216, Math.floor(i / 4) * 384, 198, 352, 18));
  const big = pill(root, '16 reels en 5 jours', 145, 880, 720, 140, 'var(--yellow)', 68);
  const A = vid(root, 'r11', 110, 470, 400, 711, 32), B = vid(root, 'r12', 570, 520, 400, 711, 32);
  const tW = s9.start + .1, tN = wt(s9, 'cinq') - .1, tAB = tN + .9, tCh = 1e9;
  ev('whoosh', tW, { dur: .5 }); W.forEach((_, i) => ev('tick', tW + .1 + i * .05, { f: 2400, amp: .25 })); ev('thump', tN, { amp: .6 }); ev('pop', tAB); ev('pop', tAB + .15);
  return t => { lab(t);
    const pw = P(t, tW, .5), ow = P(t, tAB - .1, .35);
    W.forEach((d, i) => { const p = P(t, tW + .05 * i, .35); put(d, { s: .6 + .4 * eoBack(p), op: cl(p * 3) }); });
    put(wall, { y: -260 * eo(P(t, tW, tAB - tW)), op: (1 - ow) }); wall.style.visibility = ow >= 1 ? 'hidden' : 'visible';
    const pb = P(t, tN, .4); put(big, { s: .6 + .4 * eoBack(pb), op: cl(pb * 3) * (1 - ow) }); big.style.visibility = ow >= 1 || t < tN ? 'hidden' : 'visible';
    const oc = P(t, tCh - .1, .35);
    [[A, 0], [B, 1]].forEach(([v, i]) => { const p = P(t, tAB + i * .15, .45); put(v.el, { y: (1 - eoBack(p)) * 240 + Math.sin(t * 1.4 + i) * 8 * p, r: (i ? 4 : -4) * p, s: .7 + .3 * eoBack(p), op: cl(p * 3) * (1 - oc) }); v.set(t, tAB); v.el.style.visibility = oc >= 1 || t < tAB ? 'hidden' : 'visible'; });
  };
});

/* ----- 9 — « c'est un vrai système » : le protocole en 5 étapes ----- */
const PR = ['1 · Le sujet', '2 · Le fond', '3 · Le script', '4 · Le montage', '5 · La retouche'];
scene('ressource', ['Un vrai système', 'Le protocole', ...PR], (root, m) => {
  const s10 = S(m, 's10');
  const lab = swap(root, 'lbl', [{ html: 'Un vrai système', a: s10.start }], 84, LAB_Y, 846, LAB_H);
  const c = card(root, 84, 460, 846, 1040);
  ui(c, 'Le protocole', 40, 36, 766, 80, 'font:900 60px/1 var(--font)');
  const rows = PR.map((s, i) => { const r = mk(c, 'abs', null); r.dataset.deco = ''; place(r, 40, 160 + i * 168, 766, 140); r.style.cssText += `;border-radius:30px;background:${SOFT}`;
    ui(r, s, 36, 20, 590, 100, 'font:900 56px/1 var(--font)');
    const ok = mk(r, 'abs', ICON.check()); ok.dataset.deco = ''; place(ok, 650, 30, 80, 80); ok.style.cssText += ';border-radius:50%;background:var(--green);padding:14px';
    return r; });
  const tR = PR.map((_, i) => s10.start + .3 + i * ((m.end - s10.start - 1) / PR.length));
  ev('whoosh', s10.start, { dur: .4 }); tR.forEach((a, i) => { ev('pop', a); ev('ding', a + .1, { f: 1046 + i * 120, amp: .6 }); });
  return t => { lab(t); pop(c, t, s10.start, 140); rows.forEach((r, i) => { const p = P(t, tR[i], .4); put(r, { x: (1 - eoBack(p)) * -140 + Math.sin(t * 1.7 + i) * 4 * p, op: cl(p * 3) }); }); };
});

/* ----- 10 — appel : commente « système », je t'envoie le protocole ----- */
scene('cta', ['Commente « système »', 'système', 'Je t\'envoie le protocole complet'], (root, m) => {
  const k1 = S(m, 'k1');
  const lab = swap(root, 'lbl w', [{ html: 'Commente « <span class="hl" style="margin:0 .08em;--p:1">système</span> »', a: k1.start - .1 }], 84, LAB_Y, 846, LAB_H);
  const lg = badge(root, 'claude', 440, 470, 200);
  const cm = mk(root, 'abs', null); cm.dataset.deco = ''; place(cm, 84, 760, 846, 200); cm.style.cssText += ';background:#fff;border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.35)';
  const av = mk(cm, 'abs', null); av.dataset.deco = ''; place(av, 34, 50, 100, 100); av.style.cssText += ';border-radius:50%;background:#C9C4F2';
  const ty = txt(cm, 'mname', '', 160, 40, 520, 120); ty.style.cssText += ';display:flex;align-items:center;font:900 92px/1 var(--font);color:#0F1020;letter-spacing:-.03em';
  const snd = mk(cm, 'abs', ICON.send()); snd.dataset.deco = ''; place(snd, 846 - 34 - 110, 45, 110, 110); snd.style.cssText += ';border-radius:50%;background:#6C5CE7;padding:28px';
  const doc = mk(root, 'abs', null); doc.dataset.deco = ''; place(doc, 84, 1040, 846, 260); doc.style.cssText += ';background:#fff;border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.35)';
  const di = mk(doc, 'abs', '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M12 6h16l10 10v26H12z" fill="#fff" stroke="#6C5CE7" stroke-width="3.5" stroke-linejoin="round"/><path d="M18 24h14M18 31h14" stroke="#6C5CE7" stroke-width="3.5" stroke-linecap="round"/></svg>'); di.dataset.deco = ''; place(di, 40, 50, 160, 160);
  const dt = txt(doc, 'mname', 'Je t\'envoie le protocole complet', 220, 40, 590, 180); dt.style.cssText += ';display:flex;align-items:center;font:900 56px/1.1 var(--font);color:#0F1020;letter-spacing:-.02em';
  const WORD = 'système', typeAt = k1.start + .9, ST = .12, tSend = typeAt + WORD.length * ST + .25, tDoc = wt(k1, 'envoie') - .1;
  ev('whoosh', m.start + .2, { dur: .5 }); ev('pop', m.start + .4); WORD.split('').forEach((_, i) => ev('tick', typeAt + i * ST, { f: 2600 + i * 70 })); ev('pop', tSend); ev('ding', tSend + .1, { f: 1174 }); ev('whoosh', tDoc, { dur: .4 }); ev('ding', tDoc + .3, { f: 1568 });
  return t => { lab(t);
    const pl = P(t, m.start + .3, .5); put(lg, { s: .5 + .5 * eoBack(pl), r: Math.sin(t * 1.2) * 4 * pl, op: cl(pl * 3) });
    const pc = P(t, m.start + .6, .5); put(cm, { y: (1 - eoBack(pc)) * 260, s: .94 + .06 * eoBack(pc), op: cl(pc * 3) });
    ty.textContent = WORD.slice(0, Math.floor(cl((t - typeAt) / ST, 0, WORD.length)));
    const sp = P(t, tSend, .3); snd.style.transform = `scale(${1 + .25 * Math.sin(sp * Math.PI)})`; snd.style.background = sp >= 1 ? 'var(--green)' : '#6C5CE7';
    const pd = P(t, Math.max(tDoc, tSend + .2), .5); put(doc, { y: (1 - eoBack(pd)) * 220 + Math.sin(t * 1.4) * 6 * pd, s: .9 + .1 * eoBack(pd), op: cl(pd * 3) }); doc.style.visibility = pd <= 0 ? 'hidden' : 'visible';
  };
});
