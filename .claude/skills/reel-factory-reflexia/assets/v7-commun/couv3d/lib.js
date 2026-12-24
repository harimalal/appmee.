// Mini-moteur 3D pour couvertures Reflex IA (three.js r170, rendu WebGL dans Chromium).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/addons/RoomEnvironment.js';
export { THREE, RoundedBoxGeometry };

export const V = +(new URLSearchParams(location.search).get('v') || 1);

export function stage({ canvas, fov = 28, cam = [0, 9, 9], look = [0, 0, 0], shadowSize = 14, light = [-4, 12, 6], exposure = 1.0 }) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(window.devicePixelRatio);
  renderer.setSize(1080, 1920, false);
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = exposure;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.VSMShadowMap;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.9;
  const camera = new THREE.PerspectiveCamera(fov, 1080 / 1920, 0.1, 200);
  camera.position.set(...cam); camera.lookAt(...look);
  const dl = new THREE.DirectionalLight("#ffffff", 2.2);
  dl.position.set(...light); dl.castShadow = true;
  dl.shadow.mapSize.set(2048, 2048);
  const s = shadowSize; Object.assign(dl.shadow.camera, { left: -s, right: s, top: s, bottom: -s, near: 0.5, far: 60 });
  dl.shadow.radius = 14; dl.shadow.blurSamples = 25; dl.shadow.bias = -0.0005;
  scene.add(dl);
  scene.add(new THREE.HemisphereLight('#ffffff', '#d9cfff', 0.5));
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.ShadowMaterial({ color: '#3a2d6b', opacity: 0.22 }));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  return { renderer, scene, camera, dl, ground, render: () => renderer.render(scene, camera) };
}

// --- matières
export const mat = {
  satin: (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.38, metalness: 0, clearcoat: 0.7, clearcoatRoughness: 0.22, ...o }),
  matte: (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.78, metalness: 0, sheen: 0.4, sheenColor: '#ffffff', ...o }),
  metal: (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.28, metalness: 0.85, clearcoat: 0.4, ...o }),
};

export function shadowify(o) { o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return o; }

// --- textures dessinées au canvas 2D
export async function fonts() { await Promise.all(['900 40px Inter', '800 40px Inter', '700 40px Inter', '600 40px Inter'].map(f => document.fonts.load(f))); }
export function tex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
export function img(src) { return new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = src; }); }
export function rr(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
// icônes (viewBox 24) dessinées au trait
export const ICON = {
  chat: 'M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.6A8 8 0 1 1 21 12z',
  mem: 'M12 5a3 3 0 0 0-5.8 1A3 3 0 0 0 4 11a3 3 0 0 0 2 5 3 3 0 0 0 6 1V5z M12 5a3 3 0 0 1 5.8 1A3 3 0 0 1 20 11a3 3 0 0 1-2 5 3 3 0 0 1-6 1',
  plug: 'M9 2v5 M15 2v5 M6 7h12v4a6 6 0 0 1-12 0z M12 17v5',
  skill: 'M12 3l1.8 4.6L18.5 9l-4.7 1.4L12 15l-1.8-4.6L5.5 9l4.7-1.4z M19 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z',
  make: 'M6 3h12a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z M8 8h8 M8 12h8 M8 16h5',
  clock: 'M21 12a9 9 0 1 1-18 0a9 9 0 1 1 18 0z M12 7v5l3 2',
  turn: 'M9 14L4 9l5-5 M4 9h10a6 6 0 0 1 6 6v5',
  turnR: 'M15 14l5-5-5-5 M20 9H10a6 6 0 0 0-6 6v5',
  check: 'M5 12l5 5 9-10',
  star: 'M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z',
  car: 'M5 16V11l2-5h10l2 5v5 M5 16h14 M7 19v-3 M17 19v-3 M7 12.5h.01 M17 12.5h.01',
};
export function icon(g, name, x, y, s, color, lw = 2.4, fill = false) {
  g.save(); g.translate(x, y); g.scale(s / 24, s / 24);
  g.strokeStyle = color; g.fillStyle = color; g.lineWidth = lw; g.lineCap = 'round'; g.lineJoin = 'round';
  const p = new Path2D(ICON[name]); fill ? g.fill(p) : g.stroke(p); g.restore();
}

// --- objets
export function keycap({ w = 1.6, h = 0.5, d = 1.6, r = 0.2, color = '#fff', material, top }) {
  const grp = new THREE.Group();
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 8, r), material || mat.satin(color));
  m.position.y = h / 2; grp.add(m);
  if (top) {
    const p = new THREE.Mesh(new THREE.PlaneGeometry(w - 2 * r * 0.6, d - 2 * r * 0.6), new THREE.MeshStandardMaterial({ map: top, transparent: true, roughness: 0.6 }));
    p.rotation.x = -Math.PI / 2; p.position.y = h + 0.002; grp.add(p);
  }
  return shadowify(grp);
}
export function padlock(s = 1, color = '#2B2838') {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(0.34 * s, 0.28 * s, 0.14 * s, 6, 0.05 * s), mat.satin(color, { roughness: 0.3 }));
  body.position.y = 0.14 * s; g.add(body);
  const sh = new THREE.Mesh(new THREE.TorusGeometry(0.105 * s, 0.032 * s, 18, 40, Math.PI), mat.metal('#D9D6E2'));
  sh.position.y = 0.30 * s; g.add(sh);
  const leg = new THREE.CylinderGeometry(0.032 * s, 0.032 * s, 0.06 * s, 18);
  [-1, 1].forEach(k => { const l = new THREE.Mesh(leg, sh.material); l.position.set(0.105 * s * k, 0.28 * s, 0); g.add(l); });
  const hole = new THREE.Mesh(new THREE.CylinderGeometry(0.03 * s, 0.03 * s, 0.01 * s, 18), new THREE.MeshStandardMaterial({ color: '#C9C5D6', metalness: .6, roughness: .3 }));
  hole.rotation.x = Math.PI / 2; hole.position.set(0, 0.15 * s, 0.072 * s); g.add(hole);
  return shadowify(g);
}
export function phone({ w = 3.0, h = 6.2, t = 0.3, screen, frame = '#1E1C26' }) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(w, h, t, 10, 0.42), mat.metal(frame, { roughness: 0.35, metalness: 0.6 }));
  g.add(body);
  const glass = new THREE.Mesh(new RoundedBoxGeometry(w - 0.12, h - 0.12, 0.02, 8, 0.36), mat.satin('#0B0B10', { roughness: 0.15, clearcoat: 1 }));
  glass.position.z = t / 2; g.add(glass);
  const scr = new THREE.Mesh(roundedPlane(w - 0.26, h - 0.26, 0.3), new THREE.MeshBasicMaterial({ map: screen, toneMapped: false }));
  scr.position.z = t / 2 + 0.012; g.add(scr);
  const island = new THREE.Mesh(new RoundedBoxGeometry(0.9, 0.26, 0.01, 6, 0.12), new THREE.MeshBasicMaterial({ color: '#050507' }));
  island.position.set(0, h / 2 - 0.42, t / 2 + 0.02); g.add(island);
  // boutons latéraux
  [[w / 2 + 0.015, 1.4, 0.8], [-w / 2 - 0.015, 1.7, 0.5], [-w / 2 - 0.015, 1.0, 0.5]].forEach(([x, y, l]) => {
    const b = new THREE.Mesh(new RoundedBoxGeometry(0.05, l, 0.12, 4, 0.02), body.material); b.position.set(x, y, 0); g.add(b);
  });
  return shadowify(g);
}
export function roundedPlane(w, h, r) {
  const s = new THREE.Shape(); const x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h); s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  const geo = new THREE.ShapeGeometry(s, 24);
  // UV 0..1
  const p = geo.attributes.position, uv = geo.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, (p.getX(i) + w / 2) / w, (p.getY(i) + h / 2) / h);
  return geo;
}
export function pin(color = '#E8765C', s = 1, inner = '#fff') {
  const g = new THREE.Group();
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.42 * s, 48, 32), mat.satin(color, { clearcoat: 1, roughness: 0.25 }));
  head.position.y = 1.05 * s; g.add(head);
  const cone = new THREE.Mesh(new THREE.ConeGeometry(0.30 * s, 0.75 * s, 48, 1, true), head.material);
  cone.rotation.x = Math.PI; cone.position.y = 0.56 * s; g.add(cone);
  const dot = new THREE.Mesh(new THREE.SphereGeometry(0.16 * s, 32, 16), mat.satin(inner));
  dot.position.set(0, 1.08 * s, 0.32 * s); g.add(dot);
  return shadowify(g);
}
export function car(color = '#2F6FE4', s = 1) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(0.9 * s, 0.32 * s, 1.5 * s, 6, 0.14 * s), mat.satin(color, { clearcoat: 1, roughness: 0.25 }));
  body.position.y = 0.3 * s; g.add(body);
  const cab = new THREE.Mesh(new RoundedBoxGeometry(0.74 * s, 0.3 * s, 0.8 * s, 6, 0.13 * s), mat.satin('#EAF2FF', { roughness: 0.1, clearcoat: 1 }));
  cab.position.set(0, 0.56 * s, -0.08 * s); g.add(cab);
  const wg = new THREE.CylinderGeometry(0.17 * s, 0.17 * s, 0.14 * s, 28); const wm = mat.satin('#1E1C26', { roughness: 0.6 });
  [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([x, z]) => { const w = new THREE.Mesh(wg, wm); w.rotation.z = Math.PI / 2; w.position.set(0.43 * s * x, 0.17 * s, 0.48 * s * z); g.add(w); });
  return shadowify(g);
}
export function tube(points, color, r = 0.09, closed = false) {
  const c = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)), closed, 'catmullrom', 0.0);
  return shadowify(new THREE.Mesh(new THREE.TubeGeometry(c, 400, r, 20, closed), mat.satin(color, { clearcoat: 1, roughness: 0.25 })));
}
// polyligne à coins arrondis (pour routes en angle droit)
export function roundPath(pts, rad = 0.25, y = 0) {
  const out = [];
  for (let i = 0; i < pts.length; i++) {
    const p = new THREE.Vector2(...pts[i]);
    if (i === 0 || i === pts.length - 1) { out.push([p.x, y, p.y]); continue; }
    const a = new THREE.Vector2(...pts[i - 1]), b = new THREE.Vector2(...pts[i + 1]);
    const da = a.clone().sub(p).normalize().multiplyScalar(rad), db = b.clone().sub(p).normalize().multiplyScalar(rad);
    const p1 = p.clone().add(da), p2 = p.clone().add(db);
    for (let k = 0; k <= 6; k++) { const t = k / 6; const q = p1.clone().multiplyScalar((1 - t) ** 2).add(p.clone().multiplyScalar(2 * t * (1 - t))).add(p2.clone().multiplyScalar(t * t)); out.push([q.x, y, q.y]); }
  }
  return out;
}
export function done(render) { render(); requestAnimationFrame(() => { render(); window.READY = true; }); }

// Cadre automatiquement les objets dans un rectangle écran [x0,y0,x1,y1] (pixels 1080×1920)
export function fit(camera, objs, [x0, y0, x1, y1], target) {
  const box = new THREE.Box3(); objs.forEach(o => box.expandByObject(o));
  const t = target || box.getCenter(new THREE.Vector3());
  camera.clearViewOffset(); camera.updateMatrixWorld();
  const pts = () => { const r = []; for (const x of [box.min.x, box.max.x]) for (const y of [box.min.y, box.max.y]) for (const z of [box.min.z, box.max.z]) { const p = new THREE.Vector3(x, y, z).project(camera); r.push([(p.x + 1) / 2 * 1080, (1 - p.y) / 2 * 1920]); } return r; };
  for (let k = 0; k < 8; k++) {
    camera.lookAt(t); camera.updateMatrixWorld();
    const r = pts(); const bw = Math.max(...r.map(a => a[0])) - Math.min(...r.map(a => a[0])), bh = Math.max(...r.map(a => a[1])) - Math.min(...r.map(a => a[1]));
    const s = Math.max(bw / (x1 - x0), bh / (y1 - y0));
    camera.position.copy(t.clone().add(camera.position.clone().sub(t).multiplyScalar(Math.pow(s, 0.9))));
  }
  camera.lookAt(t); camera.updateMatrixWorld();
  const r = pts(); const cx = (Math.max(...r.map(a => a[0])) + Math.min(...r.map(a => a[0]))) / 2, cy = (Math.max(...r.map(a => a[1])) + Math.min(...r.map(a => a[1]))) / 2;
  camera.setViewOffset(1080, 1920, cx - (x0 + x1) / 2, cy - (y0 + y1) / 2, 1080, 1920); camera.updateMatrixWorld();
}
