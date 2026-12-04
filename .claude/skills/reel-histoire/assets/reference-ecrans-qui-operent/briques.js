/* Briques « écrans qui travaillent » (reel n°17, standard Reflex IA du 30/11/2026). Extraites de scenes17.js : à coller dans scenesNN.js, après le module commun. */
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

