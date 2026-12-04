/* ===== commun (standard Reflex IA, validé par Hari le 30/11/2026) : ouverture jamais figée + sous-titres en bas, sur une ligne, mot surligné de la couleur de la scène =====
   À coller au début de scenesNN.js (après le commentaire d'en-tête), précédé de « const LAYERS = <assets/layers/layers.json>; » (node layers.cjs <dossier>).
   Dans scenesNN.js : scene('intro', [], introCover);  —  dans story.html, __setTime appelle window.__subs(t) (déjà branché dans story.template.html).
   OUV : réglages de l'ouverture. Retour de Hari : « le zoom est pas mal, mais encore plus incisif » → valeurs par défaut renforcées. */
const OUV = { bgZoom: .32, fgZoom: .10, kick: .05, punchFg: 1.8, punchBg: .5, pop: .28, popRot: 12, pillY: 720, subTop: 1536 };
/* --- sous-titres : groupes de mots (une ligne), qui défilent ; le mot dit est surligné de la couleur de la scène --- */
const SUB_Y = 1552, SUB_H = 104, SUB_FS = 58, SUB_W = 940;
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
  /* groupes de sens (retour de Hari, 30/11) : on coupe d'abord à la ponctuation ; un groupe trop long se coupe AVANT un mot de liaison,
     jamais juste après un article, un déterminant, une préposition ou un pronom sujet (« ton | brief », « il | fait » interdits) */
  const low = w => w.toLowerCase().replace(/^[«“(]+\s*/, '').replace(/[»”),.;:!?…\s]+$/, '');
  const GLUE = new Set(['le', 'la', 'les', 'un', 'une', 'des', 'du', 'de', 'à', 'au', 'aux', 'en', 'ton', 'ta', 'tes', 'mon', 'ma', 'mes', 'son', 'sa', 'ses', 'notre', 'votre', 'leur', 'leurs', 'ce', 'cet', 'cette', 'ces', 'il', 'elle', 'ils', 'elles', 'tu', 'je', 'on', 'nous', 'vous', 'te', 'me', 'se', 'lui', 'ne', 'pas', 'très', 'plus', 'tous', 'tout', 'toute', 'toutes', 'par', 'pour', 'avec', 'dans', 'sur', 'sans', 'et', 'ou', 'qui', 'que', 'quel', 'quelle', 'n\'importe']);
  const LIAI = new Set(['et', 'ou', 'mais', 'pour', 'avec', 'dans', 'sur', 'qui', 'que', 'quand', 'puis', 'sans', 'en', 'à', 'au', 'par', 'comme', 'si']);
  const glued = w => GLUE.has(low(w)) || /['’]$/.test(w);
  const MAXW = 7;
  const fits = ws => ws.length <= MAXW && width(ws) <= SUB_W;
  const split = ws => { if (fits(ws)) return [ws]; let best = -1, bs = -1e9;
    for (let k = 1; k < ws.length; k++) { if (glued(ws[k - 1].w)) continue;
      const sc = (LIAI.has(low(ws[k].w)) ? 3 : 0) - Math.abs(k - ws.length / 2) * .35 + (fits(ws.slice(0, k)) ? 1 : 0) + (fits(ws.slice(k)) ? 1 : 0);
      if (sc > bs) { bs = sc; best = k; } }
    if (best < 0) best = Math.ceil(ws.length / 2);
    return [...split(ws.slice(0, best)), ...split(ws.slice(best))]; };
  const G = []; let cur = [];
  const flush = () => { if (cur.length) G.push(...split(cur)); cur = []; };
  W.forEach(x => { const prev = cur[cur.length - 1];
    if (prev && (prev.se !== x.se || x.t0 - prev.t1 > .45)) flush();
    cur.push(x); if (/[.,:;!?»…]$/.test(x.w)) flush(); });
  flush();
  const grp = G.map((ws, i) => { const nx = G[i + 1]; const t0 = ws[0].t0 - .06, last = ws[ws.length - 1]; return { ws, t0, end: nx ? Math.min(nx[0].t0 - .06, last.t1 + .6) : last.t1 + .8 }; });
  const layer = mk(stage, 'abs', null); layer.style.cssText += ';left:0;top:0;width:1080px;height:1920px;z-index:102;pointer-events:none';
  const box = txt(layer, 'sub', '', 30, SUB_Y, 1020, SUB_H); box.dataset.deco = ''; box.dataset.bleed = '';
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
const fblur = (e, b) => { e.style.filter = b > .05 ? `blur(${b.toFixed(2)}px)` : 'none'; };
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
  /* le bloc du bas se lève assez pour que, même zoomé (origine y = 760), il reste au-dessus des sous-titres */
  const SMAX = 1 + OUV.fgZoom + OUV.kick * 1.4, LIFT = Math.max(0, low - 760 - (OUV.subTop - 760) / SMAX);
  const tL = t0 + .15, tIt = IT.map((_, i) => t0 + .3 + i * .14), tPl = t0 + .12, tTg = t0 + .9, tEnd = m.end - .42;
  ev('thump', tL, { amp: .6 }); tIt.forEach((a, i) => { ev('pop', a, { amp: .55 }); if (i % 2 === 0) ev('ding', a + .06, { f: 1046 + i * 130, amp: .45 }); });
  ev('whoosh', tPl, { dur: .5 }); ev('pop', tPl + .45); ev('whoosh', tEnd + .05, { dur: .5 });
  return t => {
    const z = io(P(t, tL, Math.max(.5, tEnd - tL))), pu = P(t, tEnd, .42), punch = pu * pu;
    const kk = OUV.kick * Math.sin(Math.PI * P(t, tL, .35));   /* à-coup de zoom au départ */
    bg.style.transform = `scale(${1 + OUV.bgZoom * z + kk + OUV.punchBg * punch})`;
    fg.style.transform = `scale(${(1 + OUV.fgZoom * z + kk * 1.4) * (1 + OUV.punchFg * punch)})`; fg.style.opacity = 1 - punch;
    /* flou de mouvement (retour de Hari, 30/11) : les textes et les éléments se floutent pendant qu'ils bougent vite, comme les images */
    const kb = 2.4 * Math.abs(Math.sin(Math.PI * P(t, tL, .35)));
    fblur(bg, kb * .6 + 7 * punch); fblur(fg, kb + 12 * punch); BR.forEach(e => fblur(e, 12 * punch));
    TT.forEach(e => { const p = P(t, t0 + .22, .5); e.style.transform = `scale(${1 + .07 * Math.sin(Math.PI * p)}) translateY(${Math.sin(t * 1.6) * 5 * cl((t - t0) * 2)}px)`; fblur(e, 4 * Math.sin(Math.PI * p)); });
    const lift = -LIFT * eo(P(t, tL, .6)), fl = cl((t - tL) * 2);
    IT.forEach(({ e }, i) => { const p = P(t, tIt[i], .45);
      e.style.transform = `translate(${Math.cos(t * 1.7 + i * 1.3) * 6 * fl}px,${lift + Math.sin(t * 2.1 + i * 1.1) * 10 * fl}px) rotate(${OUV.popRot * Math.sin(Math.PI * p) * (i % 2 ? -1 : 1) + Math.sin(t * 1.4 + i) * 1.5 * fl}deg) scale(${1 + OUV.pop * Math.sin(Math.PI * p)})`; fblur(e, 3.5 * Math.sin(Math.PI * p)); });
    TG.forEach(({ e }) => { const p = P(t, tTg, .6); e.style.transform = `translateY(${lift}px) rotate(${8 * Math.sin(Math.PI * 2 * p) * (1 - p)}deg) scale(${1 + .1 * Math.sin(Math.PI * p)})`; fblur(e, 3 * Math.sin(Math.PI * p)); });
    PL.forEach(({ L, e }) => { const p = eoBack(P(t, tPl, .55)), dy = (OUV.pillY - (L.cy || OUV.pillY)) * p; e.style.transform = `translateY(${dy + Math.sin(t * 1.9) * 6 * cl((t - tPl - .5) * 2)}px) scale(${1 + .08 * Math.sin(Math.PI * P(t, tPl + .4, .4))})`; fblur(e, 6 * Math.sin(Math.PI * P(t, tPl, .55))); });
  };
}
