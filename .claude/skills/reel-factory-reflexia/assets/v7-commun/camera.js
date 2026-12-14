/* ===== Module « caméra » — style « l'image illustre la voix » (REELS_COMMUN/STYLE_CAMERA.md, 7/12/2026)
   Un plateau (grand monde) par scène, une caméra qui va chercher ce que la voix dit, des éléments qui glissent (jamais de pop-up).
   Mise en page fixe : titre court en haut (y 292 → 412, change à chaque idée), image entre y 450 et 1450, sous-titres en bas (gabarit).
   Dépend du gabarit (mk, place, ui, img, swap, P, io, eo, eoBack, lerp, cl, ev, LAB_Y, LAB_H) et de REELS_COMMUN/enregistrement.js (camV4). ===== */
const VP = { y: 450, h: 1000 };
/* plateau : monde (4000 × 8000) vu à travers la fenêtre VP ; cam(t, [{t, x, y, z}]) centre la fenêtre sur (x, y) au zoom z.
   Respiration très légère (± 0,8 %) pour qu'aucune image ne fige ; flou de mouvement pendant les déplacements rapides. */
function plateau(root) {
  const v = mk(root, 'abs', null); v.dataset.deco = ''; v.dataset.bleed = ''; place(v, 0, VP.y, 1080, VP.h); v.style.overflow = 'hidden';
  const w = mk(v, 'abs', null); w.dataset.deco = ''; place(w, 0, 0, 4000, 8000); w.style.transformOrigin = '0 0';
  let last = null;
  return { v, w, cam: (t, k) => {
    const c = camV4(k, t), z = c.z * (1 + .008 * Math.sin(t * 1.3)), p = camV4(k, t - 1 / 30);
    const sp = Math.hypot((c.x - p.x) * c.z, (c.y - p.y) * c.z) * 30 + Math.abs(c.z - p.z) * 900;
    w.style.transform = `translate(${(540 - c.x * z).toFixed(1)}px,${(VP.h / 2 - c.y * z).toFixed(1)}px) scale(${z.toFixed(4)})`;
    const bl = Math.min(3, Math.max(0, (sp - 900) / 700)); w.style.filter = bl > .25 ? `blur(${bl.toFixed(1)}px)` : 'none'; last = c; return c; } };
}
/* titre de l'idée (en haut) : liste [[html, t]] ; un mot-clé coloré avec kc('mot') ; rayé avec <s> */
const kc = (s, col = 'var(--violet,#6C5CE7)') => `<span style="color:${col};margin:0 .22em">${s}</span>`;
const barre = s => `<span style="margin:0 .22em;text-decoration:line-through;text-decoration-color:#E5383B;text-decoration-thickness:.12em">${s}</span>`;
/* titres en gros (retour de Hari 7/12) : taille selon la longueur, jusqu'à 84 px, toujours sur une ligne */
const titreFs = html => { const n = html.replace(/<[^>]+>/g, '').length; return Math.max(52, Math.min(84, Math.floor(1820 / Math.max(1, n)))); };
const titres = (root, list) => swap(root, 'lbl', list.map(([html, a]) => ({ html, a, fs: titreFs(html) })), 40, LAB_Y, 1000, LAB_H);
/* boîte décorative */
const bx = (p, x, y, w, h, css = '') => { const e = mk(p, 'abs', null); e.dataset.deco = ''; place(e, x, y, w, h); e.style.cssText += ';' + css; return e; };
/* vraie capture, ENTIÈRE (largeur w, hauteur au ratio de l'image W × H) */
function capture(p, src, x, y, w, W, H, css = '') { const h = Math.round(w * H / W), b = bx(p, x, y, w, h, 'border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 24px 60px rgba(20,15,50,.22);' + css);
  const i = img(b, src); i.style.cssText += ';position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain'; return { b, x, y, w, h, s: w / W, at: (px, py) => [x + px * w / W, y + py * w / W] }; }
/* carte blanche */
const carte = (p, x, y, w, h, css = '') => bx(p, x, y, w, h, 'border-radius:28px;background:#fff;box-shadow:0 20px 50px rgba(20,15,50,.14);' + css);
/* entrée par glissement (dx, dy en px) et sortie */
const glisse = (e, t, a, dx = 0, dy = 60, d = .5) => { const p = P(t, a, d); e.style.opacity = cl(p * 2.5); e.style.transform = `translate(${((1 - eo(p)) * dx).toFixed(1)}px,${((1 - eo(p)) * dy).toFixed(1)}px)`; e.style.visibility = t < a - .02 ? 'hidden' : 'visible'; };
const glisseSort = (e, t, a, b, dx = 0, dy = 60, ox = -1100, oy = 0) => { glisse(e, t, a, dx, dy); if (t >= b) { const q = io(P(t, b, .45)); e.style.transform = `translate(${(q * ox).toFixed(1)}px,${(q * oy).toFixed(1)}px)`; e.style.opacity = 1 - q; } };
/* halo de mise en valeur (coordonnées du monde) */
const halo = (p, x, y, w, h, col = '#6C5CE7') => bx(p, x - 10, y - 10, w + 20, h + 20, `border:6px solid ${col};border-radius:16px;box-shadow:0 0 0 9999px rgba(15,16,32,.0),0 0 26px ${col}`);
const haloUpd = (e, t, a, b = 1e9) => { const p = P(t, a, .3), q = P(t, b, .3); e.style.opacity = cl(p * 2) * (1 - q); e.style.transform = `scale(${(1.12 - .12 * eoBack(p)).toFixed(3)})`; e.style.visibility = p <= 0 || q >= 1 ? 'hidden' : 'visible'; };
/* pastille de gain (résumé de l'idée) */
function pastille(p, text, x, y, w, col = '#6C5CE7', fs = 30) { const e = bx(p, x, y, w, 64, `border-radius:32px;background:${col};box-shadow:0 10px 26px rgba(20,15,50,.18);transform-origin:50% 50%`); ui(e, text, 0, 0, w, 64, `justify-content:center;font:800 ${fs}px/1 var(--font);color:#fff;white-space:nowrap`); return e; }
const pastilleUpd = (e, t, a) => { const p = P(t, a, .45); e.style.opacity = cl(p * 3); e.style.transform = `scaleX(${(.3 + .7 * eoBack(p)).toFixed(3)})`; e.style.visibility = t < a - .02 ? 'hidden' : 'visible'; };
/* étiquette « sticker » penchée (noir, italique) */
function sticker(p, text, x, y, w, fs = 40) { const e = bx(p, x, y, w, 76, 'background:#0F1020;transform-origin:50% 50%'); ui(e, text, 0, 0, w, 76, `justify-content:center;font:italic 900 ${fs}px/1 var(--font);color:#fff;white-space:nowrap;letter-spacing:-.02em`); return e; }
const stickerUpd = (e, t, a) => { const p = P(t, a, .35); e.style.opacity = cl(p * 3); e.style.transform = `rotate(-4deg) scale(${(1.6 - .6 * eoBack(p)).toFixed(3)})`; e.style.visibility = t < a - .02 ? 'hidden' : 'visible'; };
/* étiquette discrète « Reconstitution » posée dans le coin d'une interface recréée */
const recon = (p, x, y) => ui(p, 'Reconstitution', x, y, 220, 34, 'justify-content:center;border-radius:17px;background:rgba(15,16,32,.08);font:700 19px/1 var(--font);color:#6A6B80;white-space:nowrap');

/* ===== v7 (10/12/2026, retour de Hari sur les réf. n°2/9/19) : plan large, sans « Reflex IA » dans les scènes =====
   Le « REFLEX·IA » persistant (chrome) disparaît des scènes ; la couverture et l'intro animée (calques .brand) restent.
   La pastille jaune N°X reste. Fond pleine page : ronds du fond « origine » plus flous (blur 64 px dans le gabarit). */
if (typeof brand !== 'undefined') brand.style.display = 'none';

/* ===== v8 (11/12/2026, Hari sur le n°21) : main-curseur, fenêtres à onglets, aucun disclaimer à l'écran =====
   Règles : 1) pas d'étiquette « Reconstitution » / « Exemple » / source sous les écrans ; 2) fenêtres aussi grandes que possible
   (x 40 → 1040, y ≈ 440 → 1510) avec une barre d'onglets : chaque interface est un onglet, la main clique sur l'onglet pour changer ;
   3) curseur = main qui pointe, index jaune (#FFD93B), enfoncement + onde jaune au clic. Fonctions nouvelles, rien de l'existant n'est modifié. */
/* main-curseur : peau (par défaut brun foncé, main d'homme noir — Hari 11/12/2026), ongle de l'index jaune ; MAIN_SVG = version par défaut */
const HAND_SKIN = { fonce: ['#5B3A24', '#2A170B'], clair: ['#fff', '#14152A'] };
const mainSvg = (skin = 'fonce') => { const [f, s] = HAND_SKIN[skin] || HAND_SKIN.fonce;
  return '<svg viewBox="0 0 60 72" width="84" height="101" xmlns="http://www.w3.org/2000/svg"><g stroke="' + s + '" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round">'
  + '<path d="M15 42 C 7 37, 1 44, 5 51 L 17 66" fill="' + f + '"/><rect x="13" y="30" width="43" height="39" rx="13" fill="' + f + '"/>'
  + '<rect x="30" y="24" width="12" height="21" rx="6" fill="' + f + '"/><rect x="42" y="27" width="12" height="19" rx="6" fill="' + f + '"/>'
  + '<rect x="16" y="2" width="14" height="45" rx="7" fill="' + f + '"/></g><rect x="18.6" y="4.4" width="8.8" height="10" rx="4.2" fill="#FFD93B"/></svg>'; };
const MAIN_SVG = mainSvg();

/* curseur souris pixel-art jaune (Hari 11/12/2026) : flèche classique 12×19 cases de 6 px, contour sombre, pointe en haut à gauche (ancre 3,3) */
const PIX_ROWS = ['X...........','XX..........','XGX.........','XGGX........','XGGGX.......','XGGGGX......','XGGGGGX.....','XGGGGGGX....','XGGGGGGGX...','XGGGGGGGGX..','XGGGGGGGGGX.','XGGGGGGXXXXX','XGGXGGX.....','XGX.XGGX....','XX..XGGX....','X....XGGX...','.....XGGX...','......XX....','............'];
const pixelSvg = (cell = 6) => { let r = ''; PIX_ROWS.forEach((row, y) => [...row].forEach((c, x) => { if (c === '.') return; r += '<rect x="' + x * cell + '" y="' + y * cell + '" width="' + cell + '" height="' + cell + '" fill="' + (c === 'X' ? '#0B1020' : '#FFE600') + '"/>'; }));
  return '<svg viewBox="0 0 ' + 12 * cell + ' ' + 19 * cell + '" width="' + 12 * cell + '" height="' + 19 * cell + '" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" style="image-rendering:pixelated;filter:drop-shadow(0 0 4px rgba(255,230,0,.9)) drop-shadow(0 0 1px rgba(11,16,32,.9))">' + r + '</svg>'; };
const PIX_SVG = pixelSvg(), PIX_AX = 3, PIX_AY = 3;
/* curseur qui suit pts [{t, x, y}] (x, y = bout de l'index) et clique aux instants clicks */
function makeHand(root, pts, clicks = [], opts = {}) {
  const hand = !!opts.skin, AX = hand ? 32 : PIX_AX, AY = hand ? 4 : PIX_AY;   // par défaut : curseur pixel jaune ; { skin } = ancienne main
  const el = mk(root, 'abs cur', hand ? mainSvg(opts.skin) : PIX_SVG); el.dataset.deco = ''; el.style.zIndex = 60; el.style.transformOrigin = AX + 'px ' + AY + 'px'; el.style.imageRendering = hand ? 'auto' : 'pixelated';
  const rips = clicks.map(() => { const e = mk(root, 'abs', null); e.dataset.deco = ''; e.style.cssText += ';width:120px;height:120px;border-radius:50%;border:8px solid ' + (hand ? '#FFD93B' : '#FFE600') + ';box-shadow:0 0 22px ' + (hand ? 'rgba(255,217,59,.85)' : 'rgba(255,230,0,.85)') + ';z-index:59;opacity:0'; return e; });
  const pos = t => { if (t <= pts[0].t) return pts[0]; for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1]; if (t < b.t) { const p = io(P(t, a.t, b.t - a.t)); return { x: lerp(a.x, b.x, p), y: lerp(a.y, b.y, p) }; } } return pts[pts.length - 1]; };
  return { pos, el, upd(t, vis = 1) {
    const q = pos(t); let pr = 0; clicks.forEach(tc => { const p = P(t, tc - .12, .3); if (p > 0 && p < 1) pr = Math.max(pr, Math.sin(p * Math.PI)); });
    el.style.opacity = t >= pts[0].t - .05 ? vis : 0;
    el.style.transform = `translate(${(q.x - AX).toFixed(1)}px,${(q.y - AY).toFixed(1)}px) scale(${(1 - .14 * pr).toFixed(3)})`;
    rips.forEach((e, i) => { const tc = clicks[i], p = P(t, tc, .55); if (p <= 0 || p >= 1 || !vis) { e.style.opacity = 0; return; } const c = pos(tc); e.style.transform = `translate(${(c.x - 60).toFixed(1)}px,${(c.y - 60).toFixed(1)}px) scale(${(.2 + 1.1 * eo(p)).toFixed(3)})`; e.style.opacity = (1 - p).toFixed(3); }); } };
}
/* trajet de la main : départ, puis pour chaque clic {t, x, y} arrivée 0,4 s avant et repos 0,2 s après */
const handPath = (start, clicks, end) => { const pts = [start]; clicks.forEach(c => { pts.push({ t: c.t - .4, x: c.x, y: c.y }); pts.push({ t: c.t + .2, x: c.x, y: c.y }); }); if (end) pts.push(end); return pts; };
/* grande fenêtre à onglets : tabs [{n, k (logo, facultatif), dark}] ; panes[i] = zone d'affichage de l'onglet i (w × h − 86) ;
   upd(t, times) : l'onglet i devient actif à times[i] (le contenu glisse depuis la droite, l'ancien s'efface vite : jamais deux textes superposés) */
function tabWin(root, x, y, w, h, tabs) {
  const BH = 86, wd = bx(root, x, y, w, h, 'background:#fff;border-radius:32px;box-shadow:0 28px 72px rgba(20,15,50,.24);overflow:hidden'); wd.dataset.bleed = '';
  const bar = bx(wd, 0, 0, w, BH, 'background:#ECEAF3');
  const dd = bx(bar, 26, 34, 90, 22, 'display:flex;gap:12px'); ['#FF5F57', '#FEBC2E', '#28C840'].forEach(c => { const i = mk(dd, 'i', null); i.style.cssText = `width:20px;height:20px;border-radius:50%;background:${c};display:block`; });
  const n = tabs.length, x0 = 120, tw = Math.min(300, Math.floor((w - x0 - 16) / n) - 6), fs = tw < 190 ? 22 : 26;
  const tabEls = tabs.map((tb, i) => { const e = bx(bar, x0 + i * (tw + 6), 14, tw, BH - 14, 'border-radius:18px 18px 0 0;background:#DCD9E6;transition:none');
    let lx = 16; if (tb.k) { logoAt(e, tb.k, 14, (BH - 14 - 34) / 2, 34); lx = 58; }
    const lb = ui(e, tb.n, lx, 0, tw - lx - 8, BH - 14, `font:800 ${fs}px/1 var(--font);white-space:nowrap;overflow:hidden;color:${MUTED}`);
    return { e, lb, cx: x + x0 + i * (tw + 6) + tw / 2, cy: y + 14 + (BH - 14) / 2 }; });
  const panes = tabs.map(tb => { const p = bx(wd, 0, BH, w, h - BH, `overflow:hidden;background:${tb.dark ? '#0F1020' : '#fff'}`); p.style.visibility = 'hidden'; return p; });
  return { wd, bar, panes, tabEls, W: w, H: h - BH, X: x, Y: y + BH, tabXY: i => [tabEls[i].cx, tabEls[i].cy],
    upd(t, times) { let k = 0; times.forEach((a, i) => { if (t >= a) k = i; });
      tabEls.forEach((tb, i) => { const on = i === k; tb.e.style.background = on ? (tabs[i].dark ? '#0F1020' : '#fff') : '#DCD9E6'; tb.lb.style.color = on ? (tabs[i].dark ? '#fff' : INK) : MUTED; tb.e.style.transform = `translateY(${on ? 0 : 5}px)`; });
      panes.forEach((p, i) => {
        if (i === k) { const q = k === 0 ? 1 : P(t, times[k], .45); p.style.visibility = 'visible'; p.style.opacity = k === 0 ? 1 : cl((q - .2) * 3).toFixed(3); p.style.transform = `translateX(${((1 - eo(q)) * 180).toFixed(1)}px)`; }
        else if (i === k - 1) { const q = P(t, times[k], .45), o = cl(1 - q * 4); p.style.opacity = o.toFixed(3); p.style.transform = `translateX(${(-eo(q) * 180).toFixed(1)}px)`; p.style.visibility = o > 0 ? 'visible' : 'hidden'; }
        else { p.style.visibility = 'hidden'; p.style.opacity = 0; } });   /* opacité 0 aussi : un enfant en « visibility: visible » ne réapparaît pas */
      return k; } };
}

/* alias : makePixelCursor = curseur pixel jaune (makeHand le délègue par défaut) */
const makePixelCursor = (root, pts, clicks = [], opts = {}) => makeHand(root, pts, clicks, { ...opts, skin: undefined });
