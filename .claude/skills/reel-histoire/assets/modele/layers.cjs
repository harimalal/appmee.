/* Découpe cover.html en calques PNG transparents (fond, marque, titre, chaque logo/bulle, étiquette, pastille) + layers.json */
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2]); const out = path.join(dir, 'assets', 'layers'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(dir, 'cover.html')); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
  const groups = await p.evaluate(() => {
    const G = []; const add = (els, k) => { els.forEach((e, i) => { e.dataset.lay = k + (els.length > 1 ? i : ''); G.push(e.dataset.lay); }); };
    add([...document.querySelectorAll('.ph,.voile')].slice(0, 1), 'bg'); document.querySelectorAll('.voile').forEach(e => e.dataset.lay = 'bg');
    ['.brand', '.ttl', '.tag', '.pill'].forEach(s => add([...document.querySelectorAll(s)], s.slice(1)));
    add([...document.querySelectorAll('#logos > *, #bub > *')], 'it');
    return G; });
  const meta = [];
  for (const g of groups) {
    const box = await p.evaluate(g => { document.querySelectorAll('[data-lay]').forEach(e => e.style.visibility = e.dataset.lay === g ? 'visible' : 'hidden');
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; document.querySelectorAll(`[data-lay="${g}"]`).forEach(e => { const r = e.getBoundingClientRect(); x0 = Math.min(x0, r.left); y0 = Math.min(y0, r.top); x1 = Math.max(x1, r.right); y1 = Math.max(y1, r.bottom); });
      return { x0, y0, x1, y1 }; }, g);
    if (g === 'bg') { await p.screenshot({ path: path.join(out, 'bg.png') }); meta.push({ k: 'bg', x: 0, y: 0, w: 1080, h: 1920 }); continue; }
    await p.addStyleTag({ content: 'html,body,#c{background:transparent!important}' });
    const pad = 80, x = Math.max(0, Math.floor(box.x0 - pad)), y = Math.max(0, Math.floor(box.y0 - pad)), w = Math.min(1080, Math.ceil(box.x1 + pad)) - x, h = Math.min(1920, Math.ceil(box.y1 + pad)) - y;
    await p.screenshot({ path: path.join(out, g + '.png'), omitBackground: true, clip: { x, y, width: w, height: h } });
    meta.push({ k: g, x, y, w, h, cx: (box.x0 + box.x1) / 2, cy: (box.y0 + box.y1) / 2 });
  }
  fs.writeFileSync(path.join(out, 'layers.json'), JSON.stringify(meta)); console.log(path.basename(dir), meta.map(m => `${m.k}[${m.y}-${m.y + m.h}]`).join(' '));
  await b.close(); })();
