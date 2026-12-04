/* ===== reel n°20 v2 « 10 choses que Claude fait à ta place » (liste de Hari, 30/11/2026 ; retours v2 de Hari).
   Interface claude.ai reconstituée au plus près (fond crème, bulle utilisateur, réponse en police à empattements, champ « Répondre à Claude… »),
   signalée « Reconstitution ». Pour chaque usage : la ligne « À connecter » avec les vrais logos des outils.
   Vraies images : photos Unsplash (matin 0lKTASWm_UQ, notes ftQrm7D1Rw0, carton 4SOWP1p8n0I, smartphones H8-mb0OBx6s, Lisbonne WXN9I67zIcc),
   carrousels Reflex IA, site reflex-ia.com (capture du 28/11). Relevé, lettre, tableau, applis : exemples. ===== */
OUV.pillY = 2150;
const C10 = { u1: '#3B8BD4', u2: '#6C5CE7', u3: '#19A974', u4: '#E5383B', u5: '#E5A800', u6: '#E84393', u7: '#0B8F8C', u8: '#6C5CE7', u9: '#D97757', u10: '#3B8BD4' };
Object.assign(ORIG, {
  u1: ['#EAF1FB', 'rgba(59,139,212,.14)', 'rgba(108,92,231,.07)'], u2: ['#F1EFFD', 'rgba(108,92,231,.14)', 'rgba(229,56,100,.07)'],
  u3: ['#EAF7F1', 'rgba(25,169,116,.14)', 'rgba(59,139,212,.08)'], u4: ['#FBF1ED', 'rgba(229,56,59,.12)', 'rgba(255,193,7,.12)'],
  u5: ['#FFF8E1', 'rgba(229,168,0,.16)', 'rgba(59,139,212,.08)'], u6: ['#FCEFF6', 'rgba(232,67,147,.13)', 'rgba(108,92,231,.07)'],
  u7: ['#E6F6F6', 'rgba(11,143,140,.15)', 'rgba(108,92,231,.07)'], u8: ['#F1EFFD', 'rgba(108,92,231,.14)', 'rgba(229,56,100,.07)'],
  u9: ['#FDF1EA', 'rgba(217,119,87,.16)', 'rgba(255,193,7,.10)'], u10: ['#EAF1FB', 'rgba(59,139,212,.14)', 'rgba(108,92,231,.07)'] });
const OK_G = '#19A974', RED = '#E5383B', ORANGE = '#D97757';
const CROSS = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M13 13l22 22M35 13L13 35" fill="none" stroke="#fff" stroke-width="6.5" stroke-linecap="round"/></svg>';
const PDFI = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M10 4h20l10 10v30H10z" fill="#E5383B"/><path d="M30 4v10h10" fill="#F59A9C"/><text x="25" y="35" text-anchor="middle" font-family="Arial" font-weight="900" font-size="11" fill="#fff">PDF</text></svg>';
const LAW = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M24 6v34M12 40h24M10 14h28M10 14l-6 14h12zM38 14l-6 14h12z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/></svg>';
const chip = (parent, x, y, w, h, text, fs = 30, bg = '#fff', bd = '#E4E2EE') => { const r = mk(parent, 'abs', null); r.dataset.deco = ''; place(r, x, y, w, h);
  r.style.cssText += `;border-radius:${h / 2.6}px;background:${bg};border:3px solid ${bd};box-shadow:0 12px 30px rgba(20,15,50,.14)`;
  ui(r, text, 26, 0, w - 52, h, `font:900 ${fs}px/1.05 var(--font);white-space:nowrap`); return r; };
const tickBadge = (parent, x, y, d = 52, bad = false) => { const e = mk(parent, 'abs', bad ? CROSS : ICON.check()); e.dataset.deco = ''; place(e, x, y, d, d); e.style.cssText += `;border-radius:50%;background:${bad ? RED : OK_G};padding:${d * (bad ? .24 : .16)}px`; return e; };
const show = (e, t, a) => { e.style.visibility = t < a - .05 ? 'hidden' : 'visible'; };
const app = (e, t, a, dy = 26) => { const p = P(t, a, .3); e.style.opacity = cl(p * 3); e.style.transform = `translateY(${(1 - eo(p)) * dy}px)`; e.style.visibility = t < a - .02 ? 'hidden' : 'visible'; };

/* ---------- interface claude.ai (reconstitution fidèle) ---------- */
const SERIF = "'Bitstream Charter','Charter','Caladea',Georgia,serif";
const CA = { bg: '#FAF9F5', user: '#F0EEE6', ink: '#141413', mut: '#73726C', line: '#E5E2D8', acc: '#D97757' };
const IC = {
  side: '<svg viewBox="0 0 24 24" width="100%" height="100%"><rect x="3.5" y="4.5" width="17" height="15" rx="3" fill="none" stroke="#3D3D3A" stroke-width="1.7"/><path d="M9.5 4.5v15" stroke="#3D3D3A" stroke-width="1.7"/></svg>',
  neu: '<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 5v14M5 12h14" stroke="#3D3D3A" stroke-width="1.8" stroke-linecap="round"/></svg>',
  tune: '<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M4 8h9M17 8h3M4 16h3M11 16h9" stroke="#3D3D3A" stroke-width="1.8" stroke-linecap="round"/><circle cx="15" cy="8" r="2.2" fill="none" stroke="#3D3D3A" stroke-width="1.8"/><circle cx="9" cy="16" r="2.2" fill="none" stroke="#3D3D3A" stroke-width="1.8"/></svg>',
  up: '<svg viewBox="0 0 24 24" width="100%" height="100%"><path d="M12 18.5V6M6.5 11.5L12 6l5.5 5.5" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  clock: '<svg viewBox="0 0 24 24" width="100%" height="100%"><circle cx="12" cy="12" r="8.5" fill="none" stroke="#D97757" stroke-width="2"/><path d="M12 7.5V12l3 2" fill="none" stroke="#D97757" stroke-width="2" stroke-linecap="round"/></svg>',
  globe: '<svg viewBox="0 0 24 24" width="100%" height="100%"><circle cx="12" cy="12" r="8.5" fill="none" stroke="#3D3D3A" stroke-width="1.8"/><path d="M3.5 12h17M12 3.5c2.6 2.6 2.6 14.4 0 17M12 3.5c-2.6 2.6-2.6 14.4 0 17" fill="none" stroke="#3D3D3A" stroke-width="1.6"/></svg>'
};
const icon = (parent, svg, x, y, d) => { const e = mk(parent, 'abs', svg); e.dataset.deco = ''; place(e, x, y, d, d); return e; };
SAFE.wide = true;
const WY = 452, WH = 940, CW = 1000;   /* v3 (Hari : « plus grand ») : fenêtre pleine largeur x 40 → 1040, de 452 à 1392 ; dessous, la carte « Comment » */
function cai(root, title, noInput = false, wy = WY, wh = WH) {
  const W = win(root, 40, wy, CW, wh, ['claude.ai'], 'Reconstitution'); const v = W.view; v.style.background = CA.bg; const VH = wh - 70;
  icon(v, IC.side, 26, 18, 44); icon(v, IC.neu, CW - 26 - 44, 18, 44);
  ui(v, title, 120, 10, CW - 240, 64, 'justify-content:center;font:600 30px/1 var(--font);color:#3D3D3A;white-space:nowrap');
  const hr = mk(v, 'abs', null); hr.dataset.deco = ''; place(hr, 0, 82, CW, 2); hr.style.background = CA.line;
  const C = { W, v, VH };
  if (noInput) return C;
  const IW = CW - 44, ib = mk(v, 'abs', null); ib.dataset.deco = ''; place(ib, 22, VH - 20 - 128, IW, 128); ib.style.cssText += `;border-radius:28px;background:#fff;border:2px solid ${CA.line};box-shadow:0 8px 22px rgba(60,50,30,.07)`;
  C.inp = ui(ib, '', 26, 8, IW - 52, 58, `font:500 31px/1 var(--font);color:${CA.ink};white-space:nowrap;overflow:hidden`);
  const pb = icon(ib, IC.neu, 20, 70, 44); pb.style.cssText += `;border:2px solid ${CA.line};border-radius:12px;padding:8px`;
  const tb = icon(ib, IC.tune, 76, 70, 44); tb.style.cssText += `;border:2px solid ${CA.line};border-radius:12px;padding:8px`;
  ui(ib, 'Opus 5.5', IW - 22 - 56 - 18 - 170, 70, 170, 44, `justify-content:flex-end;font:500 25px/1 var(--font);color:${CA.mut};white-space:nowrap`);
  C.sb = icon(ib, IC.up, IW - 22 - 56, 64, 56); C.sb.style.cssText += `;border-radius:14px;background:${CA.acc};padding:12px`;
  return C;
}
/* saisie dans le champ : plusieurs messages possibles [[texte, début, fin], …] ; envoyé à fin + 0,2 s */
const PH = 'Répondre à Claude…';
function caType(C, msgs, t) {
  const cur = msgs.find(([, a, b]) => t >= a && t < b + .22);
  if (!cur) { C.inp.textContent = PH; C.inp.style.color = '#9B998F'; }
  else { typeIn(C.inp, cur[0], t, cur[1], cur[2]); if (!C.inp.textContent) { C.inp.textContent = PH; C.inp.style.color = '#9B998F'; } else C.inp.style.color = CA.ink; }
  let s = 1; msgs.forEach(([, , b]) => { const p = P(t, b + .04, .22); s *= 1 - .16 * Math.sin(Math.PI * p); }); C.sb.style.transform = `scale(${s})`; C.sb.style.opacity = cur ? 1 : .45;
}
const sendEv = msgs => msgs.forEach(([, a, b]) => { ticks(a, Math.max(3, Math.min(10, Math.ceil((b - a) / .1))), 2500); ev('pop', b + .12, { amp: .45 }); ev('whoosh', b + .14, { dur: .25, amp: .3 }); });
const uMsg = (C, text, y, w) => ui(C.v, text, CW - 24 - w, y, w, 72, `justify-content:flex-start;padding:0 24px;border-radius:22px;background:${CA.user};font:500 30px/1.2 var(--font);color:${CA.ink};white-space:nowrap`);
const cText = (C, y, h, w = CW - 60, fs = 31) => ui(C.v, '', 30, y, w, h, `align-items:flex-start;display:block;font:400 ${fs}px/1.42 ${SERIF};color:${CA.ink};letter-spacing:0`);
const spark = (C, x, y) => logoAt(C.v, 'claude', x, y, 44);
const sparkUpd = (e, t, a, b) => { e.style.opacity = t >= a - .05 ? 1 : 0; const on = t >= a && t < b; e.style.transform = `rotate(${on ? t * 260 : 0}deg) scale(${on ? 1 + .1 * Math.sin(t * 9) : 1})`; };
function fileCard(parent, x, y, w, title, sub, svg = PDFI, h = 104) {
  const c = mk(parent, 'abs', null); c.dataset.deco = ''; place(c, x, y, w, h); c.style.cssText += `;border-radius:18px;background:#fff;border:2px solid ${CA.line};box-shadow:0 6px 16px rgba(60,50,30,.06)`;
  const d = h - 32, ib = mk(c, 'abs', svg); ib.dataset.deco = ''; place(ib, 16, 16, d, d); ib.style.cssText += `;border-radius:12px;background:${CA.user};padding:${d * .16}px`;
  const tx = 16 + d + 18;
  if (!sub) { ui(c, title, tx, 0, w - tx - 16, h, `font:700 28px/1 var(--font);color:${CA.ink};white-space:nowrap`); return { c }; }
  ui(c, title, tx, h / 2 - 40, w - tx - 16, 44, `font:700 28px/1 var(--font);color:${CA.ink};white-space:nowrap`);
  const s = ui(c, sub, tx, h / 2 + 4, w - tx - 16, 36, `font:500 24px/1 var(--font);color:${CA.mut};white-space:nowrap`); return { c, s };
}
/* carte « Comment » (v3, Hari : gros logos des outils + comment faire, à l'écran) : en bas, au-dessus des sous-titres */
const HOW = {
  u1: [[['gmail', 'Gmail'], ['gcal', 'Agenda']], 'Connecte Gmail et Agenda, puis crée une tâche planifiée « brief » chaque matin.'],
  u2: [[['claude', 'Claude']], 'Joins tes éléments bruts, dis le document voulu et le style : « Rédige le rapport technique en PDF ».'],
  u3: [[['claude', 'Claude'], ['gmail', 'Gmail']], 'Joins tes relevés de l\'année et demande : « Trouve mes abonnements oubliés ».'],
  u4: [[['claude', 'Claude'], ['gmail', 'Gmail']], 'Envoie la photo du colis et demande la réclamation avec les articles de loi.'],
  u5: [[['claude', 'Web']], 'Envoie les offres ou une photo, et demande : « Lequel prendre ? ».'],
  u6: [[['claude', 'Claude Code']], 'Décris ton activité et demande tes posts du mois, carrousels compris.'],
  u7: [[['claude', 'Claude Code'], ['github', 'GitHub'], ['cloudflare', 'Cloudflare']], 'Décris ton activité : Claude Code crée le site et le met en ligne.'],
  u8: [[['claude', 'Claude']], 'Décris l\'appli voulue, teste-la, puis clique sur « Publier » pour la partager.'],
  u9: [[['claude', 'Web']], 'Donne tes dates et ton budget, et demande une appli de voyage modifiable.'],
  u10: [[['gmail', 'Gmail'], ['gdrive', 'Drive'], ['gcal', 'Agenda'], ['chrome', 'Chrome']], 'Connecte tes outils, puis demande ce que tu veux. Tu valides chaque achat.'] };
const howCopy = id => ['Comment :', ...HOW[id][0].map(x => x[1]), HOW[id][1]];
/* étiquette = le GAIN (v3, Hari : « commence toujours par le gain ») + frise des 10 points + carte « Comment » */
function head(root, k, text, s, color, id) {
  const lab = swap(root, 'lbl', [{ html: text, a: s.start - .1 }], 40, LAB_Y, 1000, LAB_H);
  const row = mk(root, 'abs', null); row.dataset.deco = ''; place(row, 315, 412, 450, 20);
  const dts = [...Array(10)].map((_, i) => { const d = mk(row, 'abs', null); d.dataset.deco = ''; place(d, i * 46, 0, i + 1 === k ? 40 : 18, 18); d.style.cssText += `;border-radius:9px;background:${i + 1 <= k ? color : 'rgba(15,16,32,.14)'};opacity:${i + 1 < k ? .45 : 1}`; return d; });
  const hc = id ? (() => { const [tools, text2] = HOW[id]; const card = mk(root, 'abs', null); card.dataset.deco = ''; place(card, 40, 1404, 1000, 136);
    card.style.cssText += ';z-index:22;border-radius:30px;background:rgba(255,255,255,.97);box-shadow:0 18px 44px rgba(20,15,50,.18)';
    const tiles = tools.map(([lg, name], i) => { const tl = mk(card, 'abs', null); tl.dataset.deco = ''; place(tl, 18 + i * 104, 10, 96, 116);
      logoAt(tl, lg, 14, 4, 68); ui(tl, name, -6, 80, 108, 30, 'justify-content:center;font:800 19px/1 var(--font);white-space:nowrap'); return tl; });
    const x0 = 18 + tools.length * 104 + 14;
    ui(card, `<span><b style="color:${color}">Comment :</b> ${text2}</span>`, x0, 10, 890 - x0, 116, 'display:flex;align-items:center;font:700 27px/1.25 var(--font);white-space:normal');
    return { card, tiles }; })() : null;
  if (hc) { const a = s.start + .35; ev('pop', a, { amp: .35 }); hc.tiles.forEach((_, i) => ev('pop', a + .15 + i * .1, { amp: .3 })); }
  return t => { lab(t); const p = P(t, s.start - .1, .4); dts[k - 1].style.transform = `scaleX(${.45 + .55 * eoBack(p)})`; dts[k - 1].style.transformOrigin = '0 50%';
    if (hc) { const a = s.start + .35, q = P(t, a, .45); hc.card.style.opacity = cl(q * 3); hc.card.style.transform = `translateY(${(1 - eoBack(q)) * 60}px)`; hc.card.style.visibility = q <= 0 ? 'hidden' : 'visible';
      hc.tiles.forEach((tl, i) => { const r = P(t, a + .15 + i * .1, .4); tl.style.transform = `scale(${.4 + .6 * eoBack(r)}) rotate(${(1 - r) * (i % 2 ? 10 : -10)}deg)`; }); } };
}

/* ----- 0 — ouverture : la couverture en calques ----- */
/* briques de mots-clés : elles sortent de derrière le logo Claude Code, puis défilent de gauche à droite (retour de Hari : pas sur l'image de couverture) */
const KWS = [['Mails', 'Brief du matin', 'Agenda', 'Rapport', 'PDF', 'Contrat', 'Devis', 'Factures'],
  ['Argent', 'Abonnements', 'Budget', 'Réclamation', 'Comparatif', 'Recherche web', 'CV', 'Livre blanc'],
  ['Voyage', 'Liste des tâches', 'Gestion de projet', 'Planning', 'Formation', 'Posts', 'Carrousels'],
  ['Site web', 'Appli', 'Code', 'Tableaux', 'Traduction', 'Résumé', 'Idées', 'Mails clients']];
const KCV = document.createElement('canvas').getContext('2d'); KCV.font = "900 32px 'Inter Display','Inter','Helvetica Neue',Arial,sans-serif";
const KCOL = ['#EA4335', '#6C5CE7', '#19A974', '#D97757', '#3B8BD4', '#E5A800', '#E84393', '#0B8F8C'];
scene('intro', KWS.flat(), (root, m) => {
  const upd = introCover(root, m); const bgEl = root.querySelector('img[src*="layers/bg"]').parentElement;
  const L = LAYERS.find(l => l.k.startsWith('it')), ox = L.cx, oy = L.cy;
  const box = mk(root, 'abs', null); box.dataset.deco = ''; box.dataset.bleed = ''; place(box, 0, 0, 1080, 1920); bgEl.after(box);
  const RY = [1080, 1180, 1280, 1380], SP = [70, -0, 90, 60];
  const rows = KWS.map((ws, r) => { const row = mk(box, 'abs', null); row.dataset.deco = ''; row.dataset.bleed = ''; place(row, 0, RY[r], 4000, 80); row.style.cssText += ';display:flex;gap:16px;align-items:center;width:max-content';
    const els = []; [0, 1].forEach(rep => ws.forEach((w, i) => { const e = document.createElement('div'); e.innerHTML = `<i style="width:18px;height:18px;border-radius:5px;background:${KCOL[(i + r * 3) % 8]};display:block;margin-right:12px;flex:none"></i>${w}`; e.style.cssText = 'display:flex;align-items:center;height:76px;flex:none;padding:0 26px 0 20px;border-radius:20px;background:#fff;color:#0F1020;font:900 32px/1 var(--font);letter-spacing:-.015em;white-space:nowrap;box-shadow:0 12px 28px rgba(0,0,0,.4)'; e.dataset.bleed = ''; e.dataset.deco = ''; row.appendChild(e); els.push(e); }));
    return { row, els, W: 0, a: m.start + .45 + r * .18, r }; });
  rows.forEach(o => { ev('whoosh', o.a, { dur: .35, amp: .3 }); ev('pop', o.a + .1, { amp: .35 }); });
  return t => { upd(t); const pu = P(t, m.end - .42, .42), punch = pu * pu;
    rows.forEach(o => { const p = P(t, o.a, .6), q = eoBack(p); const sp = 120 + 40 * o.r;
      if (!o.W) o.W = (o.row.scrollWidth + 16) / 2; const off = ((t - m.start) * sp) % o.W; o.row.style.left = '0px'; o.row.style.transform = `translateX(${(off - o.W).toFixed(1)}px)`;   /* à t = 0 : la 2e copie commence à x = 0, comme sur la couverture */
      o.row.style.opacity = 1 - punch;   /* présentes dès l'image 0 (comme sur la couverture), elles défilent tout de suite */
      const bl = punch * 10 + 1.2 + 2.5 * Math.abs(Math.sin(Math.PI * P(t, m.start + .15, .35))); o.row.style.filter = `blur(${bl.toFixed(2)}px)`; }); };
});

/* ----- 1 — zéro mail raté : le brief du matin (tâche planifiée, exemple) ----- */
const L1 = '1 · Zéro mail raté';
scene('u1', [L1, ...howCopy('u1'), 'Brief du matin', 'Tâche planifiée · chaque jour à 7 h 00', 'Bonjour ! Voici ton brief du lundi.', 'À ne pas rater', 'Facture EDF · à payer avant demain', 'Devis Martin · attend ta réponse', 'École · réunion jeudi 18 h', 'Tes rendez-vous', '10 h · Comptable', 'Peut attendre', '14 newsletters', 'Exemple', 'Claude', 'Ton brief du matin est prêt', '7 h 00'], (root, m) => {
  const s = S(m, 's1'), hd = head(root, 1, L1, s, C10.u1, 'u1');
  const ph = picture(root, 'assets/photos/matin.jpg', 40, WY, CW, 230, 30); ph.querySelector('img').style.objectPosition = '50% 35%';
  const nt = mk(root, 'abs', null); nt.dataset.deco = ''; place(nt, 70, WY + 20, 940, 104); nt.style.cssText += ';z-index:5;border-radius:26px;background:rgba(255,255,255,.95);box-shadow:0 14px 34px rgba(0,0,0,.25)';
  logoAt(nt, 'claude', 22, 24, 56); ui(nt, 'Claude', 96, 14, 300, 38, 'font:900 29px/1 var(--font)'); ui(nt, 'Ton brief du matin est prêt', 96, 54, 700, 38, `font:600 28px/1 var(--font);color:${MUTED}`);
  const hh = pill(root, '7 h 00', 64, WY + 154, 160, 56, '#fff', 30); hh.style.zIndex = 5;
  const C = cai(root, 'Brief du matin', true, 690, 702); const v = C.v; C.W.wd.style.zIndex = 6;
  const tk = mk(v, 'abs', null); tk.dataset.deco = ''; place(tk, 30, 96, 640, 48); tk.style.cssText += ';border-radius:999px;background:#FFF3EC';
  icon(tk, IC.clock, 14, 9, 30); ui(tk, 'Tâche planifiée · chaque jour à 7 h 00', 54, 0, 580, 48, `font:600 26px/1 var(--font);color:${ORANGE};white-space:nowrap`);
  exTag(v, CW - 30 - 150, 97);
  const hi = cText(C, 150, 50); const HI = 'Bonjour ! Voici ton brief du lundi.';
  const sec = (y, tx, col) => ui(v, tx, 30, y, 600, 40, `font:800 28px/1 var(--font);color:${col};white-space:nowrap`);
  const row = (y, lg, tx, bg) => { const r = mk(v, 'abs', null); r.dataset.deco = ''; place(r, 30, y, CW - 60, 50); r.style.cssText += `;border-radius:16px;background:${bg}`; logoAt(r, lg, 14, 8, 34); ui(r, tx, 64, 0, CW - 140, 50, 'font:700 29px/1 var(--font);white-space:nowrap'); return r; };
  const s1 = sec(206, 'À ne pas rater', RED), R1 = [['gmail', 'Facture EDF · à payer avant demain'], ['gmail', 'Devis Martin · attend ta réponse'], ['gmail', 'École · réunion jeudi 18 h']].map(([l, x], i) => row(248 + i * 56, l, x, 'rgba(229,56,59,.08)'));
  const s2 = sec(420, 'Tes rendez-vous', C10.u1), R2 = row(458, 'gcal', '10 h · Comptable', 'rgba(59,139,212,.09)');
  const s3 = sec(518, 'Peut attendre', MUTED), R3 = row(556, 'gmail', '14 newsletters', '#F0EEE6');
  const sp = spark(C, CW - 74, 560);
  const tW = s.start + .7, tR = Math.max(tW + .9, wt(s, 'urgences') - .35), tV = wt(s, 'rendez') - .3, tA = wt(s, 'attendre') - .3;
  ev('ding', s.start + .25, { f: 1568 }); ev('whoosh', tW, { dur: .4 }); R1.forEach((_, i) => { ev('pop', tR + i * .16, { amp: .45 }); }); ev('thump', tR, { amp: .4 }); ev('pop', tV, { amp: .4 }); ev('pop', tA, { amp: .35 });
  return t => { hd(t); pop(ph, t, s.start - .05, 60); const pn = P(t, s.start + .15, .4); nt.style.opacity = cl(pn * 3); nt.style.transform = `translateY(${(1 - eoBack(pn)) * -60}px)`; show(nt, t, s.start + .15);
    pop(hh, t, s.start + .1, 30); show(hh, t, s.start + .1);
    const pw = P(t, tW, .45); put(C.W.wd, { y: 200 * (1 - eo(pw)), op: cl(pw * 3) }); C.W.wd.style.visibility = pw <= 0 ? 'hidden' : 'visible';
    typeIn(hi, HI, t, tW + .3, tW + .9); app(tk, t, tW + .2);
    app(s1, t, tR - .1); R1.forEach((r, i) => app(r, t, tR + i * .16)); app(s2, t, tV - .1); app(R2, t, tV); app(s3, t, tA - .1); app(R3, t, tA); sparkUpd(sp, t, tW + .3, tA + .3); };
});

/* ----- 2 — des heures de rédaction : éléments bruts → long document technique, PDF ou Word mis en forme (retour de Hari, 1/12) ----- */
const L2 = '2 · Des heures de rédaction';
const WORDI = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M10 4h20l10 10v30H10z" fill="#2B579A"/><path d="M30 4v10h10" fill="#7FA3DA"/><text x="25" y="35" text-anchor="middle" font-family="Arial" font-weight="900" font-size="13" fill="#fff">W</text></svg>';
const TXTI = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M10 4h20l10 10v30H10z" fill="#8C8FA8"/><path d="M30 4v10h10" fill="#C9CBD8"/><path d="M16 24h16M16 30h16M16 36h10" stroke="#fff" stroke-width="3"/></svg>';
const XLSI = '<svg viewBox="0 0 48 48" width="100%" height="100%"><path d="M10 4h20l10 10v30H10z" fill="#1D7A46"/><path d="M30 4v10h10" fill="#7CC49B"/><text x="25" y="35" text-anchor="middle" font-family="Arial" font-weight="900" font-size="13" fill="#fff">X</text></svg>';
scene('u2', [L2, ...howCopy('u2'), 'Répondre à Claude…', 'Opus 5.5', 'Rapport technique', 'notes-chantier.txt', 'mesures.xlsx', 'TXT', 'XLSX', 'Rédige le rapport technique, style sobre et bleu', 'Voici ton rapport, avec sommaire, schémas et annexes.', 'Rapport technique', 'PDF · Télécharger', 'Word · Télécharger', 'Sommaire', 'Exemple'], (root, m) => {
  const s = S(m, 's2'), hd = head(root, 2, L2, s, C10.u2, 'u2');
  const C = cai(root, 'Rapport technique'); exTag(C.v, 30, 100);
  const tE = s.start + 1.2, tA = Math.max(tE + .6, wt(s, 'type') - .2), tRd = Math.max(tA + 1.6, wt(s, 'redige') - .2);
  const MSG = [['Rédige le rapport technique, style sobre et bleu', tA, tRd - .3]], tS = MSG[0][2] + .22;
  const ph = picture(C.v, 'assets/photos/notes.jpg', CW - 24 - 230, 96, 230, 220, 18); ph.style.boxShadow = 'none';
  const f1 = fileCard(C.v, CW - 24 - 230 - 16 - 330, 96, 330, 'notes-chantier.txt', 'TXT', TXTI, 100), f2 = fileCard(C.v, CW - 24 - 230 - 16 - 330, 214, 330, 'mesures.xlsx', 'XLSX', XLSI, 100);
  const ub = uMsg(C, 'Rédige le rapport technique, style sobre et bleu', 332, 680);
  const tx = cText(C, 420, 50); const TX = 'Voici ton rapport, avec sommaire, schémas et annexes.';
  const tP = Math.max(tS + .5, wt(s, 'pdf') - .2), tW = Math.max(tP + .3, wt(s, 'word') - .2), tY = Math.max(tW + .4, wt(s, 'style') - .3);
  const F1 = fileCard(C.v, 30, 486, 500, 'Rapport technique', 'PDF · Télécharger', PDFI, 100), F2 = fileCard(C.v, 30, 600, 500, 'Rapport technique', 'Word · Télécharger', WORDI, 100);
  /* aperçu du document mis en forme (exemple) : bandeau bleu, titre, sommaire, schéma */
  const pg = mk(C.v, 'abs', null); pg.dataset.deco = ''; place(pg, 560, 470, 410, 236); pg.style.cssText += ';border-radius:14px;background:#fff;box-shadow:0 14px 34px rgba(20,15,50,.18);overflow:hidden';
  const band = mk(pg, 'abs', null); band.dataset.deco = ''; place(band, 0, 0, 410, 64); band.style.background = '#1F4E9C';
  ui(band, 'Rapport technique', 20, 0, 370, 64, 'font:900 28px/1 var(--font);color:#fff;white-space:nowrap');
  ui(pg, 'Sommaire', 20, 76, 200, 32, 'font:800 22px/1 var(--font);color:#1F4E9C');
  [0, 1, 2].forEach(i => { const l = mk(pg, 'abs', null); l.dataset.deco = ''; place(l, 20, 116 + i * 22, 180 - i * 30, 10); l.style.cssText += ';border-radius:5px;background:#D6DEEE'; });
  const ch = mk(pg, 'abs', null); ch.dataset.deco = ''; place(ch, 230, 84, 160, 132); ch.style.cssText += ';border-radius:10px;background:#EEF3FB';
  [44, 76, 58, 100].forEach((h, i) => { const bb = mk(ch, 'abs', null); bb.dataset.deco = ''; place(bb, 16 + i * 36, 120 - h, 24, h); bb.style.cssText += ';border-radius:4px;background:#2E6BD6;transform-origin:50% 100%'; });
  sendEv(MSG); [ph, f1.c, f2.c].forEach((_, i) => ev('pop', tE + i * .15, { amp: .4 })); ev('ding', tP + .1, { f: 1318 }); ev('pop', tW, { amp: .45 }); ev('whoosh', tY, { dur: .4 }); ev('ding', tY + .2, { f: 1760 });
  return t => { hd(t); winIn(C.W.wd, t, s.start - .05); caType(C, MSG, t);
    app(ph, t, tE); app(f1.c, t, tE + .15); app(f2.c, t, tE + .3); app(ub, t, tS + .05); typeIn(tx, TX, t, tS + .25, tS + .9); show(tx, t, tS + .25);
    app(F1.c, t, tP); app(F2.c, t, tW);
    const pp = P(t, tY, .45); pg.style.opacity = cl(pp * 3); pg.style.transform = `translateY(${(1 - eoBack(pp)) * 60}px) rotate(${(1 - eo(pp)) * 4}deg)`; show(pg, t, tY);
    [...ch.children].forEach((bb, i) => { bb.style.transform = `scaleY(${eoBack(P(t, tY + .3 + i * .1, .4))})`; }); };
});

/* ----- 3 — gagne de l'argent : les abonnements non résiliés, chiffrés, et les mails pour résilier (exemple) ----- */
const L3 = '3 · Gagne de l\'argent';
scene('u3', [L3, ...howCopy('u3'), 'Répondre à Claude…', 'Opus 5.5', 'Mes abonnements', 'releves-2026.pdf', 'PDF', 'Trouve mes abonnements oubliés', "J'ai lu tes 12 relevés. 3 abonnements que tu n'utilises plus :", 'Streaming vidéo', 'Salle de sport', 'Appli photo', '13,99 € / mois', '29,90 € / mois', '2,99 € / mois', '562,56 € par an', 'Mails de résiliation prêts', 'Gmail · brouillons', 'Exemple'], (root, m) => {
  const s = S(m, 's3'), hd = head(root, 3, L3, s, C10.u3, 'u3');
  const C = cai(root, 'Mes abonnements'); exTag(C.v, 30, 100);
  const MSG = [['Trouve mes abonnements oubliés', s.start + .2, Math.max(s.start + 1.1, wt(s, 'repere'))]], tS = MSG[0][2] + .22;
  const fc = fileCard(C.v, CW - 24 - 400, 96, 400, 'releves-2026.pdf', 'PDF', PDFI, 96);
  const ub = uMsg(C, 'Trouve mes abonnements oubliés', 204, 490);
  const tx = cText(C, 292, 50); const TX = "J'ai lu tes 12 relevés. 3 abonnements que tu n'utilises plus :";
  const tT = Math.max(tS + .15, wt(s, 'resilies') - .3), tC = Math.max(tT + 1.4, wt(s, 'chiffre') - .2), tM = Math.max(tC + .5, wt(s, 'prepare') - .2);
  const R = [['Streaming vidéo', '13,99 € / mois'], ['Salle de sport', '29,90 € / mois'], ['Appli photo', '2,99 € / mois']].map(([n, p], i) => { const r = mk(C.v, 'abs', null); r.dataset.deco = ''; place(r, 30, 350 + i * 60, CW - 60, 52); r.style.cssText += ';border-radius:14px;background:rgba(229,56,59,.07)';
    ui(r, n, 20, 0, 460, 52, 'font:700 29px/1 var(--font)'); ui(r, p, CW - 60 - 20 - 300, 0, 300, 52, `justify-content:flex-end;font:800 29px/1 var(--font);color:${RED}`); return r; });
  const tot = pill(C.v, '562,56 € par an', 30, 546, 440, 72, RED, 40); tot.style.color = '#fff';
  const mail = fileCard(C.v, 490, 540, CW - 30 - 490, 'Mails de résiliation prêts', 'Gmail · brouillons', '<img src="assets/logos/gmail.png" style="width:100%;height:100%;object-fit:contain">', 84);
  sendEv(MSG); R.forEach((_, i) => { ev('pop', tT + .8 + i * .16, { amp: .4 }); }); ev('thump', tC, { amp: .6 }); ev('ding', tC + .05, { f: 1175 }); ev('pop', tM, { amp: .45 }); ev('ding', tM + .1, { f: 1760 });
  return t => { hd(t); winIn(C.W.wd, t, s.start - .05); caType(C, MSG, t);
    app(fc.c, t, tS); app(ub, t, tS + .05); typeIn(tx, TX, t, tT, tT + .7); show(tx, t, tT);
    R.forEach((r, i) => app(r, t, tT + .8 + i * .16));
    const pc = P(t, tC, .35); tot.style.opacity = cl(pc * 3); tot.style.transform = `scale(${1.25 - .25 * eoBack(pc)})`; show(tot, t, tC);
    app(mail.c, t, tM); };
});

/* ----- 4 — fais valoir tes droits : colis abîmé, réclamation avec l'article de loi (photo réelle, lettre d'exemple) ----- */
const L4 = '4 · Fais valoir tes droits';
scene('u4', [L4, ...howCopy('u4'), 'Répondre à Claude…', 'Opus 5.5', 'Colis abîmé', 'Mon colis est arrivé abîmé', "Le vendeur est responsable jusqu'à la livraison. Voici ta réclamation :", 'Objet : colis livré endommagé', 'Article L. 216-4 du Code de la consommation', 'Prête à envoyer'], (root, m) => {
  const s = S(m, 's4'), hd = head(root, 4, L4, s, C10.u4, 'u4');
  const C = cai(root, 'Colis abîmé');
  const MSG = [['Mon colis est arrivé abîmé', s.start + .2, Math.max(s.start + 1, wt(s, 'photo') + .1)]], tS = MSG[0][2] + .22;
  const ph = picture(C.v, 'assets/photos/carton.jpg', CW - 24 - 300, 96, 300, 210, 18); ph.style.boxShadow = 'none';
  const ub = uMsg(C, 'Mon colis est arrivé abîmé', 318, 460);
  const tx = cText(C, 404, 50); const TX = "Le vendeur est responsable jusqu'à la livraison. Voici ta réclamation :";
  const tRd = Math.max(tS + .15, wt(s, 'redige') - .3), tA = Math.max(tRd + .9, wt(s, 'loi') - .3), tF = wt(s, 'faveur') + .1;
  const L = mk(C.v, 'abs', null); L.dataset.deco = ''; place(L, 30, 494, CW - 60, 214); L.style.cssText += `;border-radius:18px;background:#fff;border:2px solid ${CA.line}`;
  ui(L, 'Objet : colis livré endommagé', 24, 12, 700, 50, 'font:800 30px/1 var(--font)');
  const law = mk(L, 'abs', null); law.dataset.deco = ''; place(law, 16, 64, CW - 92, 84); law.style.cssText += `;border-radius:18px;background:#FFF1F1;border:4px solid ${RED}`;
  const ic = mk(law, 'abs', LAW); ic.dataset.deco = ''; place(ic, 14, 10, 60, 60); ic.style.cssText += `;border-radius:50%;background:${RED};padding:10px`;
  ui(law, 'Article L. 216-4 du Code de la consommation', 90, 0, CW - 200, 76, 'font:900 30px/1.1 var(--font)');
  const okp = pill(L, 'Prête à envoyer', 16, 158, 340, 46, OK_G, 26); okp.style.color = '#fff';
  sendEv(MSG); ev('thump', tA + .1, { amp: .6 }); ev('ding', tA + .2, { f: 1175 }); ev('ding', tF + .1, { f: 1760 });
  return t => { hd(t); winIn(C.W.wd, t, s.start - .05); caType(C, MSG, t);
    app(ph, t, tS); app(ub, t, tS + .05); typeIn(tx, TX, t, tRd, tRd + .8); show(tx, t, tRd);
    app(L, t, tRd + .6); const pl = P(t, tA, .4); law.style.opacity = cl(pl * 3); law.style.transform = `scale(${1.15 - .15 * eoBack(pl)})`;
    pop(okp, t, tF, 20); show(okp, t, tF); };
});

/* ----- 5 — au meilleur prix : il épluche les offres et te dit laquelle prendre (photo réelle, tableau d'exemple) ----- */
const L5 = '5 · Au meilleur prix';
scene('u5', [L5, ...howCopy('u5'), 'Répondre à Claude…', 'Opus 5.5', 'Quel smartphone ?', 'Lequel prendre ?', 'Recherche sur le web · 24 sources', 'Offre A', 'Offre B', 'Offre C', 'Prix', 'Garantie', 'Avis clients', 'Mon conseil : offre C', 'Exemple', '€€€', '€€', '1 an', '6 mois', '2 ans', '★★★★', '★★★', '★★★★★'], (root, m) => {
  const s = S(m, 's5'), hd = head(root, 5, L5, s, C10.u5, 'u5');
  const C = cai(root, 'Quel smartphone ?');
  const MSG = [['Lequel prendre ?', s.start + .1, s.start + .7]], tS = MSG[0][2] + .22;
  const ph = picture(C.v, 'assets/photos/phones.jpg', CW - 24 - 340, 96, 340, 200, 18); ph.style.boxShadow = 'none';
  const ub = uMsg(C, 'Lequel prendre ?', 308, 290);
  const se = mk(C.v, 'abs', null); se.dataset.deco = ''; place(se, 30, 394, 540, 56); se.style.cssText += `;border-radius:999px;background:#fff;border:2px solid ${CA.line}`;
  icon(se, IC.globe, 16, 12, 32); const sspin = mk(se, 'abs', SPIN); sspin.dataset.deco = ''; place(sspin, 540 - 50, 12, 32, 32);
  ui(se, 'Recherche sur le web · 24 sources', 60, 0, 430, 56, `font:600 26px/1 var(--font);color:${CA.mut};white-space:nowrap`);
  const bc = pill(C.v, 'Mon conseil : offre C', 590, 394, CW - 30 - 590, 56, OK_G, 28); bc.style.color = '#fff';
  const T = mk(C.v, 'abs', null); T.dataset.deco = ''; place(T, 30, 464, CW - 60, 244); T.style.cssText += `;border-radius:18px;background:#fff;border:2px solid ${CA.line};overflow:hidden`;
  exTag(T, 16, 10, 130);
  const X0 = 280, CWD = 196;
  ['Offre A', 'Offre B', 'Offre C'].forEach((c, j) => ui(T, c, X0 + j * CWD, 8, CWD - 10, 50, 'justify-content:center;font:900 29px/1 var(--font)'));
  const best = mk(T, 'abs', null); best.dataset.deco = ''; place(best, X0 + 2 * CWD - 4, 4, CWD - 2, 236); best.style.cssText += `;border-radius:16px;border:4px solid ${OK_G};background:rgba(25,169,116,.08)`;
  const rowsN = [['Prix', 'prix', 1], ['Garantie', 'garanties', 0], ['Avis clients', 'avis', 0]], vals = [['€€€', '€€', '€€'], ['1 an', '6 mois', '2 ans'], ['★★★★', '★★★', '★★★★★']];
  const R = rowsN.map(([n, w, k], i) => { const y = 64 + i * 58; const lab = ui(T, n, 20, y, 260, 54, `font:800 28px/1 var(--font);color:${MUTED}`);
    const cs = vals[i].map((v, j) => ui(T, v, X0 + j * CWD, y, CWD - 10, 54, `justify-content:center;font:900 ${v.includes('★') ? 27 : 29}px/1 var(--font);color:${v.includes('★') ? '#E5A800' : '#0F1020'}`)); return { lab, cs, a: wt(s, w, k) - .3 }; });
  const tE = Math.max(tS + .1, wt(s, 'epluche') - .1), tB = wt(s, 'laquelle') - .2;
  sendEv(MSG); ev('whoosh', tE, { dur: .4 }); ticks(tE + .1, 8, 2700); R.forEach(r => ev('pop', r.a, { amp: .4 })); ev('ding', tB, { f: 1760 }); ev('pop', tB + .05);
  return t => { hd(t); winIn(C.W.wd, t, s.start - .05); caType(C, MSG, t);
    app(ph, t, tS); app(ub, t, tS + .05); app(se, t, tE); sspin.style.opacity = t >= R[0].a ? 0 : 1; sspin.style.transform = `rotate(${t * 420}deg)`;
    app(T, t, R[0].a - .3);
    R.forEach(({ lab, cs, a }) => { const p = P(t, a, .3); lab.style.opacity = cl(p * 3); cs.forEach((c, j) => { const q = P(t, a + j * .08, .3); c.style.opacity = cl(q * 3); c.style.transform = `translateY(${(1 - eo(q)) * 14}px)`; }); });
    const pb = P(t, tB, .4); best.style.opacity = cl(pb * 3); best.style.transform = `scale(${1.06 - .06 * eoBack(pb)})`; pop(bc, t, tB + .1, 20); show(bc, t, tB + .1); };
});

/* barre de saisie claude.ai seule (scènes 6, 7, 9) */
function caBar(root, x, y, w, h = 96) { const b = mk(root, 'abs', null); b.dataset.deco = ''; place(b, x, y, w, h); b.style.cssText += `;z-index:20;border-radius:28px;background:#fff;border:2px solid ${CA.line};box-shadow:0 16px 36px rgba(20,15,50,.16)`;
  logoAt(b, 'claude', 20, (h - 46) / 2, 46); const tx = ui(b, '', 82, 0, w - 82 - 90, h, `font:600 31px/1 var(--font);color:${CA.ink};white-space:nowrap;overflow:hidden`);
  const sb = icon(b, IC.up, w - 20 - 58, (h - 58) / 2, 58); sb.style.cssText += `;border-radius:14px;background:${CA.acc};padding:12px`; return { b, tx, sb }; }

/* ----- 6 — un mois de contenu en une soirée (vrais carrousels Reflex IA) ----- */
const L6 = '6 · Un mois de contenu';
scene('u6', [L6, ...howCopy('u6'), 'Prépare mes posts de décembre', '30 posts prêts', 'reflexia'], (root, m) => {
  const s = S(m, 's6'), hd = head(root, 6, L6, s, C10.u6, 'u6');
  const ph = mk(root, 'abs', null); ph.dataset.deco = ''; place(ph, 270, WY, 540, 790); ph.style.cssText += ';border-radius:56px;background:#0F1020;box-shadow:0 30px 70px rgba(20,15,50,.35)';
  const scr = mk(ph, 'abs', null); scr.dataset.deco = ''; place(scr, 18, 18, 504, 754); scr.style.cssText += ';border-radius:40px;overflow:hidden;background:#fff';
  ui(scr, 'reflexia', 24, 14, 300, 50, 'font:900 26px/1 var(--font)');
  const strip = mk(scr, 'abs', null); strip.dataset.deco = ''; place(strip, 0, 70, 504 * 6, 630);
  [1, 2, 3, 4, 5, 6].forEach((k, i) => { const d = picture(strip, `assets/photos/car${k}.jpg`, i * 504, 0, 504, 630, 0); d.style.boxShadow = 'none'; });
  const cnt = pill(root, '30 posts prêts', 700, WY + 30, 320, 80, C10.u6, 34); cnt.style.color = '#fff'; cnt.style.zIndex = 21;
  const bar = caBar(root, 40, 1270, CW);
  const TY = 'Prépare mes posts de décembre', tA = s.start + .15, tB = Math.max(s.start + 1.2, wt(s, 'posts') - .1), swipes = [0, 1, 2, 3].map(i => tB + .4 + i * .5);
  ticks(tA, 9, 2500); ev('pop', tB + .2, { amp: .5 }); ev('ding', tB + .3, { f: 1568 }); swipes.forEach(a => ev('whoosh', a, { dur: .25, amp: .3 }));
  return t => { hd(t); pop(ph, t, s.start, 140); pop(bar.b, t, s.start - .05, 30); typeIn(bar.tx, TY, t, tA, tB); bar.sb.style.transform = `scale(${1 - .16 * Math.sin(Math.PI * P(t, tB + .05, .22))})`;
    let x = 0; swipes.forEach(a => { x += io(P(t, a, .4)); }); strip.style.transform = `translateX(${-x * 504}px)`;
    pop(cnt, t, tB + .2, 40); show(cnt, t, tB + .2); };
});

/* ----- 7 — ton site pro, sans agence (vrai site reflex-ia.com, fait avec Claude Code, sur GitHub et Cloudflare) ----- */
const L7 = '7 · Ton site, sans agence';
scene('u7', [L7, ...howCopy('u7'), 'Fais-moi le site de mon activité', 'Fait avec Claude'], (root, m) => {
  const s = S(m, 's7'), hd = head(root, 7, L7, s, C10.u7, 'u7');
  const W = win(root, 40, WY, CW, 800, ['reflex-ia.com']); const sh = shot(W.view, 'assets/shots/site-accueil.jpg', 1080, 2246);
  const bar = caBar(root, 40, 1270, CW);
  const fc = mk(root, 'abs', null); fc.dataset.deco = ''; place(fc, 380, 1160, 540, 86); fc.style.cssText += ';z-index:21;border-radius:999px;background:#0F1020;box-shadow:0 18px 40px rgba(20,15,50,.3)';
  logoAt(fc, 'claude', 26, 14, 58); ui(fc, 'Fait avec Claude', 100, 0, 420, 86, 'font:900 40px/1 var(--font);color:#fff');
  const TY = 'Fais-moi le site de mon activité', tA = s.start + .15, tB = s.start + 1.4, tW = tB + .25, tC = wt(s, 'claude') - .4;
  ticks(tA, 10, 2500); ev('pop', tB + .15, { amp: .45 }); ev('whoosh', tW, { dur: .4 }); ev('whoosh', tW + 1, { dur: .5, amp: .3 }); ev('ding', tC + .2, { f: 1760 }); ev('pop', tC + .25);
  return t => { hd(t); pop(bar.b, t, s.start - .05, 30); typeIn(bar.tx, TY, t, tA, tB); bar.sb.style.transform = `scale(${1 - .16 * Math.sin(Math.PI * P(t, tB + .05, .22))})`;
    winIn(W.wd, t, tW); sh.upd(t, tW + .1, [{ t: tW, x: 0, y: 0, z: .926 }, { t: tW + .9, x: 0, y: 0, z: .926 }, { t: Math.max(tW + 1, tC - .1), x: 0, y: 1450, z: .926 }, { t: Math.max(tW + 1.1, m.end), x: 0, y: 1500, z: .93 }]);
    pop(fc, t, tC + .2, 40); show(fc, t, tC + .2); };
});

/* ----- 8 — ton outil sur mesure : appli codée devant toi, partagée en un lien (artifact, exemple) ----- */
const CODE8 = ['const devis = [', "  { client: 'Martin', statut: 'Accepté' },", "  { client: 'Léa', statut: 'Envoyé' },", '];', 'function Devis() {'];
const L8 = '8 · Ton outil sur mesure';
scene('u8', [L8, ...howCopy('u8'), 'Répondre à Claude…', 'Opus 5.5', 'Mon appli de devis', 'Fais-moi une appli pour suivre mes devis', ...CODE8, 'Mes devis', 'Martin · Cuisine', 'Léa · Salle de bain', 'Hugo · Terrasse', 'Envoyé', 'Accepté', 'Payé', 'Publier', 'Lien copié', 'Exemple'], (root, m) => {
  const s = S(m, 's8'), hd = head(root, 8, L8, s, C10.u8, 'u8');
  const C = cai(root, 'Mon appli de devis');
  const MSG = [['Fais-moi une appli pour suivre mes devis', s.start + .2, s.start + 1.5]], tS = MSG[0][2] + .22;
  const ub = uMsg(C, 'Fais-moi une appli pour suivre mes devis', 100, 660);
  const cd = mk(C.v, 'abs', null); cd.dataset.deco = ''; place(cd, 30, 192, CW - 60, 230); cd.style.cssText += ';border-radius:18px;background:#1F1E1D;overflow:hidden';
  const CL = CODE8.map((l, i) => ui(cd, l, 22, 16 + i * 40, CW - 100, 40, 'font:600 26px/1 var(--mono);color:#E6E6F0;white-space:pre'));
  const A = mk(C.v, 'abs', null); A.dataset.deco = ''; place(A, 30, 192, CW - 60, 516); A.style.cssText += `;border-radius:22px;background:#fff;border:2px solid ${CA.line};overflow:hidden`;
  const AW = CW - 60, hb = mk(A, 'abs', null); hb.dataset.deco = ''; place(hb, 0, 0, AW, 84); hb.style.background = C10.u8; ui(hb, 'Mes devis', 26, 0, 400, 84, 'font:900 38px/1 var(--font);color:#fff'); exTag(hb, AW - 24 - 150, 19);
  const ST = ['Envoyé', 'Accepté', 'Payé'], SC = { 'Envoyé': '#DCE9F8', 'Accepté': '#FFE9A8', 'Payé': '#BDEBD7' };
  const rows = [['Martin · Cuisine', 1], ['Léa · Salle de bain', 0], ['Hugo · Terrasse', 2]].map(([n, k], i) => { const r = mk(A, 'abs', null); r.dataset.deco = ''; place(r, 20, 104 + i * 86, AW - 40, 74); r.style.cssText += ';border-radius:16px;background:#F7F5FB';
    ui(r, n, 22, 0, 500, 74, 'font:800 30px/1 var(--font);white-space:nowrap'); const tg = pill(r, ST[k], AW - 40 - 20 - 210, 13, 210, 48, SC[ST[k]], 26); return { r, tg, k }; });
  const pub = pill(A, 'Publier', 20, 380, 240, 72, CA.acc, 31); pub.style.color = '#fff';
  const lk = pill(A, 'Lien copié', 280, 380, 300, 72, OK_G, 31); lk.style.color = '#fff';
  const tCd = tS + .15, tApp = Math.max(tCd + 1, wt(s, 'devant') - .2), tP = Math.max(tApp + 1, wt(s, 'partages') - .1), tL = Math.max(tP + .4, wt(s, 'lien') - .1);
  const tClk = tApp + .55, VY = WY + 70, AX = 40 + 30, AY = VY + 192;
  const cur = makeCursor(root, [{ t: tApp + .2, x: 980, y: 1300 }, { t: tClk, x: AX + AW - 150, y: AY + 104 + 86 + 37 }, { t: tP, x: AX + 140, y: AY + 380 + 36 }]); const clk = makeClicks(root, cur, [tClk, tP + .1]);
  sendEv(MSG); ticks(tCd, 12, 2800); ev('whoosh', tApp, { dur: .45 }); ev('pop', tClk, { amp: .45 }); ev('pop', tP + .1, { amp: .5 }); ev('ding', tL + .1, { f: 1760 });
  return t => { hd(t); winIn(C.W.wd, t, s.start - .05); caType(C, MSG, t); app(ub, t, tS + .05);
    app(cd, t, tCd); CL.forEach((l, i) => { l.style.opacity = t >= tCd + i * .14 ? 1 : 0; }); if (t >= tApp) cd.style.visibility = 'hidden';
    const pa = P(t, tApp, .4); A.style.opacity = cl(pa * 3); A.style.transform = `scale(${.92 + .08 * eoBack(pa)})`; show(A, t, tApp);
    const on = t >= tClk, tg = rows[1].tg; tg.textContent = on ? 'Accepté' : 'Envoyé'; tg.style.background = on ? SC['Accepté'] : SC['Envoyé']; tg.style.transform = `scale(${1 + .15 * Math.sin(Math.PI * P(t, tClk, .3))})`;
    pub.style.transform = `scale(${1 - .1 * Math.sin(Math.PI * P(t, tP + .1, .3))})`;
    cur.upd(t, t >= tApp + .2 && t < tL + .4 ? 1 : 0); clk(t); pop(lk, t, tL, 20); show(lk, t, tL); };
});

/* ----- 9 — un voyage sans prise de tête, dans une appli que tu modifies en lui parlant (photo réelle de Lisbonne, appli d'exemple) ----- */
const L9 = '9 · Voyage sans prise de tête';
scene('u9', [L9, ...howCopy('u9'), 'Lisbonne · 4 jours', 'Billets', 'Hôtel', 'Visites', 'Budget', 'Ajoute une journée à Sintra', 'Jour 5 · Sintra', 'Exemple'], (root, m) => {
  const s = S(m, 's9'), hd = head(root, 9, L9, s, C10.u9, 'u9');
  const ap = mk(root, 'abs', null); ap.dataset.deco = ''; place(ap, 40, WY, CW, 800); ap.style.cssText += ';border-radius:40px;background:#fff;box-shadow:0 26px 64px rgba(20,15,50,.26);overflow:hidden';
  const pic = picture(ap, 'assets/photos/lisbonne.jpg', 0, 0, CW, 300, 0); pic.style.boxShadow = 'none';
  ui(ap, 'Lisbonne · 4 jours', 30, 222, 600, 64, 'font:900 46px/1 var(--font);color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.6)'); exTag(ap, CW - 30 - 150, 24);
  const parts = [['Billets', 'billets'], ['Hôtel', 'hotel'], ['Visites', 'visites'], ['Budget', 'budget']];
  const P5 = parts.map(([n, w], i) => { const r = mk(ap, 'abs', null); r.dataset.deco = ''; place(r, 26, 322 + i * 84, CW - 52, 72); r.style.cssText += ';border-radius:18px;background:#F7F5FB';
    ui(r, n, 24, 0, 500, 72, 'font:900 32px/1 var(--font)'); const ck = tickBadge(r, CW - 52 - 22 - 48, 12, 48); return { r, ck, a: wt(s, w) - .3 }; });
  const day = mk(ap, 'abs', null); day.dataset.deco = ''; place(day, 26, 322 + 4 * 84, CW - 52, 72); day.style.cssText += `;border-radius:18px;background:#FFF1E6;border:3px solid ${ORANGE}`; ui(day, 'Jour 5 · Sintra', 24, 0, 500, 66, 'font:900 32px/1 var(--font)');
  const bar = caBar(root, 40, 1270, CW);
  const tPa = wt(s, 'modifies') - .5, TXT = 'Ajoute une journée à Sintra', tSd = tPa + 1;
  ev('whoosh', s.start, { dur: .4 }); P5.forEach(o => { ev('pop', o.a, { amp: .4 }); ev('tick', o.a + .1, { f: 2500, amp: .3 }); }); ticks(tPa, 10, 2600); ev('pop', tSd + .1, { amp: .45 }); ev('pop', tSd + .3, { amp: .55 }); ev('ding', tSd + .4, { f: 1760 });
  return t => { hd(t); pop(ap, t, s.start, 140); pic.querySelector('img').style.transform = `scale(${1.05 + .08 * io(P(t, s.start, m.end - s.start))})`;
    P5.forEach(({ r, ck, a }) => { const p = P(t, a, .3); ck.style.opacity = cl(p * 3); ck.style.transform = `scale(${.5 + .5 * eoBack(p)})`; r.style.background = p > 0 ? 'rgba(25,169,116,.10)' : '#F7F5FB'; });
    pop(bar.b, t, tPa - .3, 30); show(bar.b, t, tPa - .3); typeIn(bar.tx, t < tSd + .2 ? TXT : '', t, tPa, tSd); bar.sb.style.transform = `scale(${1 - .16 * Math.sin(Math.PI * P(t, tSd + .05, .22))})`;
    const pd = P(t, tSd + .3, .4); day.style.opacity = cl(pd * 3); day.style.transform = `translateX(${(1 - eoBack(pd)) * 120}px)`; show(day, t, tSd + .3); };
});

/* ----- 10 — un vrai assistant : mails, Drive, agenda ; il retrouve un document, prépare tes achats (reconstitution) ----- */
const L10 = '10 · Un vrai assistant';
scene('u10', [L10, ...howCopy('u10'), 'Répondre à Claude…', 'Opus 5.5', 'Mon assistant', 'Retrouve la facture de ma chaudière', 'Trouvée dans ton Drive :', 'Facture chaudière · mars 2025', 'PDF · Drive', "Commande les filtres pour l'entretien", 'Panier prêt', 'Valider', 'Validé', 'Exemple'], (root, m) => {
  const s = S(m, 's10'), hd = head(root, 10, L10, s, C10.u10, 'u10');
  const C = cai(root, 'Mon assistant'); exTag(C.v, 30, 100);
  const con = [['gmail', 'mails'], ['gdrive', 'drive'], ['gcal', 'agenda']].map(([lg, w], i) => { const c = mk(C.v, 'abs', null); c.dataset.deco = ''; place(c, CW - 30 - 3 * 80 + i * 80, 94, 70, 70); c.style.cssText += `;border-radius:18px;background:#fff;border:3px solid ${CA.line}`;
    logoAt(c, lg, 12, 12, 40); return { c, a: wt(s, w) - .3 }; });
  const t1a = Math.max(s.start + 1.2, wt(s, 'retrouve') - .5), t1b = t1a + .9, t2a = t1b + .5, t2b = Math.max(t2a + .7, wt(s, 'achats') - .2);
  const MSG = [['Retrouve la facture de ma chaudière', t1a, t1b], ["Commande les filtres pour l'entretien", t2a, t2b]];
  const u1 = uMsg(C, 'Retrouve la facture de ma chaudière', 180, 580), tx = cText(C, 266, 48), TX = 'Trouvée dans ton Drive :';
  const fd = fileCard(C.v, 30, 318, 600, 'Facture chaudière · mars 2025', 'PDF · Drive', PDFI, 96);
  const u2 = uMsg(C, "Commande les filtres pour l'entretien", 432, 620);
  const cart = mk(C.v, 'abs', null); cart.dataset.deco = ''; place(cart, 30, 522, CW - 60, 186); cart.style.cssText += `;border-radius:24px;background:#fff;border:4px solid ${OK_G};box-shadow:0 14px 34px rgba(20,15,50,.10)`;
  logoAt(cart, 'chrome', 26, 20, 56); ui(cart, 'Panier prêt', 98, 18, 500, 60, 'font:900 40px/1 var(--font)'); const vb = pill(cart, 'Valider', 26, 96, 300, 72, OK_G, 34); vb.style.color = '#fff';
  const tF = t1b + .5, tC = t2b + .4, tV = Math.max(tC + .5, wt(s, 'valider') - .05), VY = WY + 70;
  const cur = makeCursor(root, [{ t: tV - .6, x: 980, y: 1380 }, { t: tV, x: 40 + 30 + 26 + 150, y: VY + 522 + 132 }]); const clk = makeClicks(root, cur, [tV]);
  con.forEach(o => { ev('pop', o.a, { amp: .4 }); ev('ding', o.a + .05, { f: 1175, amp: .3 }); }); sendEv(MSG); ev('ding', tF + .1, { f: 1318 }); ev('whoosh', tC, { dur: .4 }); ev('pop', tV); ev('ding', tV + .1, { f: 1760 });
  return t => { hd(t); winIn(C.W.wd, t, s.start - .05); caType(C, MSG, t);
    con.forEach(({ c, a }) => { const p = P(t, a, .35); c.style.borderColor = p > 0 ? OK_G : CA.line; c.style.transform = `scale(${1 + .2 * Math.sin(Math.PI * p)})`; });
    app(u1, t, t1b + .22); typeIn(tx, TX, t, t1b + .35, t1b + .7); show(tx, t, t1b + .35); app(fd.c, t, tF);
    app(u2, t, t2b + .22); pop(cart, t, tC, 40); show(cart, t, tC);
    cur.upd(t, t >= tV - .6 ? 1 : 0); clk(t); const pv = P(t, tV, .3); vb.style.transform = `scale(${1 - .08 * Math.sin(Math.PI * pv)})`; vb.textContent = pv >= 1 ? 'Validé' : 'Valider'; };
});

/* ----- 11 — appel : commente « dix » ----- */
scene('cta', ['Commente « 10 »', '10', 'Je t\'envoie les 10 prompts'], (root, m) => {
  const k1 = S(m, 'k1');
  const lab = swap(root, 'lbl w', [{ html: 'Commente « <span class="hl" style="margin:0 .08em;--p:1">10</span> »', a: k1.start - .1 }], 84, LAB_Y, 846, LAB_H);
  const lg = badge(root, 'claude', 440, 470, 200);
  const cm = mk(root, 'abs', null); cm.dataset.deco = ''; place(cm, 84, 760, 846, 200); cm.style.cssText += ';background:#fff;border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.35)';
  const av = mk(cm, 'abs', null); av.dataset.deco = ''; place(av, 34, 50, 100, 100); av.style.cssText += ';border-radius:50%;background:#C9C4F2';
  const ty = txt(cm, 'mname', '', 160, 40, 520, 120); ty.style.cssText += ';display:flex;align-items:center;font:900 92px/1 var(--font);color:#0F1020;letter-spacing:-.03em';
  const snd = mk(cm, 'abs', ICON.send()); snd.dataset.deco = ''; place(snd, 846 - 34 - 110, 45, 110, 110); snd.style.cssText += ';border-radius:50%;background:#6C5CE7;padding:28px';
  const doc = mk(root, 'abs', null); doc.dataset.deco = ''; place(doc, 84, 1040, 846, 260); doc.style.cssText += ';background:#fff;border-radius:40px;box-shadow:0 24px 60px rgba(0,0,0,.35)';
  const di = mk(doc, 'abs', PDFI); di.dataset.deco = ''; place(di, 40, 50, 150, 160);
  const dt = txt(doc, 'mname', 'Je t\'envoie les 10 prompts', 220, 40, 590, 180); dt.style.cssText += ';display:flex;align-items:center;font:900 54px/1.1 var(--font);color:#0F1020;letter-spacing:-.02em';
  const WORD = '10', typeAt = k1.start + .45, ST = .12, tSend = typeAt + WORD.length * ST + .15, tDoc = wt(k1, 'envoie') - .1;
  ev('whoosh', m.start + .2, { dur: .5 }); ev('pop', m.start + .4); WORD.split('').forEach((_, i) => ev('tick', typeAt + i * ST, { f: 2600 + i * 70 })); ev('pop', tSend); ev('ding', tSend + .1, { f: 1174 }); ev('ding', tDoc + .3, { f: 1568 });
  return t => { lab(t);
    const pl = P(t, m.start + .3, .5); put(lg, { s: .5 + .5 * eoBack(pl), r: Math.sin(t * 1.2) * 4 * pl, op: cl(pl * 3) });
    const pc = P(t, m.start + .4, .5); put(cm, { y: (1 - eoBack(pc)) * 260, s: .94 + .06 * eoBack(pc), op: cl(pc * 3) });
    ty.textContent = WORD.slice(0, Math.floor(cl((t - typeAt) / ST, 0, WORD.length)));
    const sp = P(t, tSend, .3); snd.style.transform = `scale(${1 + .25 * Math.sin(sp * Math.PI)})`; snd.style.background = sp >= 1 ? 'var(--green)' : '#6C5CE7';
    const pd = P(t, Math.max(tDoc, tSend + .2), .5); put(doc, { y: (1 - eoBack(pd)) * 220 + Math.sin(t * 1.4) * 6 * pd, s: .9 + .1 * eoBack(pd), op: cl(pd * 3) }); doc.style.visibility = pd <= 0 ? 'hidden' : 'visible'; };
});
