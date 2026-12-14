/* Veille YouTube Shorts (gratuit) : node veille-shorts.cjs "requête 1" "requête 2" ... > rapport.json
   Playwright sur les pages publiques de YouTube (pas de connexion, pas de contournement). Abonnés lus sur la page de la chaîne.
   Sortie : JSON classé par ratio vues/abonnés ; valeurs inconnues = null (jamais inventées). */
const { chromium } = require('playwright');
const num = s => { if (!s) return null; s = String(s).replace(/ | /g, ' ').toLowerCase(); const m = s.match(/([\d.,]+)\s*(k|m|md|b|mil|mio|thousand|million|billion)?/); if (!m) return null; const u = m[2]; let v = u ? parseFloat(m[1].replace(',', '.')) : parseFloat(m[1].replace(/[.,]/g, '')); if (u === 'k' || u === 'mil' || u === 'thousand') v *= 1e3; else if (u === 'm' || u === 'mio' || u === 'million') v *= 1e6; else if (u === 'md' || u === 'b' || u === 'billion') v *= 1e9; return Math.round(v); };
const dur = t => { if (!t) return null; const p = t.split(':').map(Number); return p.length === 2 ? p[0] * 60 + p[1] : p.length === 3 ? p[0] * 3600 + p[1] * 60 + p[2] : null; };
const ageDays = t => { if (!t) return null; const m = t.toLowerCase().match(/(\d+)\s*(second|minute|hour|heure|day|jour|week|semaine|month|mois|year|an)/); if (!m) return null; const n = +m[1], u = m[2]; return u.startsWith('sec') || u.startsWith('min') || u.startsWith('hour') || u.startsWith('heure') ? 0 : u.startsWith('day') || u.startsWith('jour') ? n : u.startsWith('week') || u.startsWith('sem') ? n * 7 : u.startsWith('month') || u === 'mois' ? n * 30 : n * 365; };
(async () => {
  const queries = process.argv.slice(2); if (!queries.length) { console.error('usage: node veille-shorts.cjs "requête" ...'); process.exit(1); }
  const browser = await chromium.launch(); const ctx = await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } });
  await ctx.addCookies([{ name: 'SOCS', value: 'CAI', domain: '.youtube.com', path: '/' }]);
  const page = await ctx.newPage(); const vids = new Map();
  for (const q of queries) {
    await page.goto('https://www.youtube.com/results?hl=en&gl=US&search_query=' + encodeURIComponent(q + ' shorts'), { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {});
    await page.waitForTimeout(2500);
    for (let k = 0; k < 4; k++) { await page.mouse.wheel(0, 4000); await page.waitForTimeout(900); }
    const items = await page.evaluate(() => { const out = []; const walk = o => { if (!o || typeof o !== 'object') return; const v = o.shortsLockupViewModel; if (v) out.push({ id: v.onTap?.innertubeCommand?.reelWatchEndpoint?.videoId, acc: v.accessibilityText }); for (const k in o) walk(o[k]); }; walk(window.ytInitialData); return out; });
    for (const it of items) { if (!it.id || vids.has(it.id)) continue; const m = (it.acc || '').match(/^(.*), ([\d.,]+(?: (?:thousand|million|billion))?) views?, (.*) - play Short$/); if (!m) continue; vids.set(it.id, { id: it.id, title: m[1], views: m[2], when: m[3], query: q }); }
  }
  const top = [...vids.values()].filter(v => num(v.views)).sort((a, b) => num(b.views) - num(a.views)).slice(0, +process.env.TOP || 40);
  for (const v of top) {   // page du short : chaîne + date ; puis page de la chaîne : abonnés
    await page.goto('https://www.youtube.com/shorts/' + v.id + '?hl=en', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {}); await page.waitForTimeout(900);
    const meta = await page.evaluate(() => { const r = window.ytInitialPlayerResponse; const m = r?.microformat?.playerMicroformatRenderer; return { owner: m?.ownerChannelName || null, handle: m?.ownerProfileUrl ? new URL(m.ownerProfileUrl).pathname : null, date: m?.publishDate || null, len: +r?.videoDetails?.lengthSeconds || null }; });
    v.owner = meta.owner; v.handle = meta.handle; v.date = meta.date; v.len = meta.len;
  }
  const chan = new Map(); const res = [];
  for (const v of top) {
    if (v.len && v.len > 60) continue;
    if (v.handle && !chan.has(v.handle)) { await page.goto('https://www.youtube.com' + v.handle + '?hl=en', { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(() => {}); await page.waitForTimeout(1000); const subs = await page.evaluate(() => { const t = document.documentElement.innerHTML; const m = t.match(/([\d.,]+[KMB]?) subscribers/); return m ? m[1] : null; }); chan.set(v.handle, num(subs)); }
    const views = num(v.views), subs = v.handle ? chan.get(v.handle) : null, age = v.date ? Math.max(1, Math.round((Date.now() - Date.parse(v.date)) / 864e5)) : null;
    res.push({ titre: v.title, lien: 'https://www.youtube.com/shorts/' + v.id, chaine: v.owner, abonnes: subs, vues: views, duree_s: v.len, publie: v.date, quand: v.when, age_jours: age, ratio: views && subs ? +(views / subs).toFixed(2) : null, vues_par_mois: views && age ? Math.round(views / (age / 30.4)) : null, requete: v.query });
  }
  res.sort((a, b) => (b.ratio || 0) - (a.ratio || 0));
  console.log(JSON.stringify({ date: new Date().toISOString().slice(0, 10), requetes: queries, total: res.length, resultats: res }, null, 1));
  await browser.close();
})();
