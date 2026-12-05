// iPhone: abrir en el visor de Apple lo que se ha montado (varias máquinas, cada una en su sitio y con su giro).
// El USDZ se hace en el propio móvil a partir de los modelos ya cargados.
// Como el visor de Apple no dibuja aristas ni el tono por chapa, el inox se reparte en 6 grises por chapa
// (igual que herramientas/glb2usdz.py) para que las piezas se distingan.
import * as THREE from 'three';
import { USDZExporter } from 'three/addons/exporters/USDZExporter.js';

const TONES = [0.30, 0.352, 0.404, 0.456, 0.508, 0.56].map(g => new THREE.MeshStandardMaterial({
  color: new THREE.Color().setRGB(g, g * 1.01, g * 1.04, THREE.LinearSRGBColorSpace), metalness: 0.55, roughness: 0.42 }));
const split = new WeakMap();   // geometría de inox -> [geometría por tono]

function compact(geo, tris) {
  const idx = geo.index ? geo.index.array : null, pos = geo.attributes.position, nor = geo.attributes.normal;
  const map = new Map(), P = [], N = [], I = [];
  for (const t of tris) for (let k = 0; k < 3; k++) {
    const v = idx ? idx[t * 3 + k] : t * 3 + k;
    let j = map.get(v);
    if (j === undefined) { j = map.size; map.set(v, j); P.push(pos.getX(v), pos.getY(v), pos.getZ(v)); if (nor) N.push(nor.getX(v), nor.getY(v), nor.getZ(v)); }
    I.push(j);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  if (nor) g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); else g.computeVertexNormals();
  g.setIndex(I); return g;
}
function byTone(geo) {
  if (split.has(geo)) return split.get(geo);
  const col = geo.attributes.color, idx = geo.index ? geo.index.array : null;
  const nTri = (idx ? idx.length : geo.attributes.position.count) / 3, tone = new Float32Array(nTri);
  let lo = Infinity, hi = -Infinity;
  for (let t = 0; t < nTri; t++) {
    let s = 0; for (let k = 0; k < 3; k++) s += col ? col.getX(idx ? idx[t * 3 + k] : t * 3 + k) : 1;
    tone[t] = s / 3; lo = Math.min(lo, tone[t]); hi = Math.max(hi, tone[t]);
  }
  const bins = TONES.map(() => []), span = Math.max(hi - lo, 1e-6);
  for (let t = 0; t < nTri; t++) bins[Math.min(TONES.length - 1, Math.floor((tone[t] - lo) / span * TONES.length))].push(t);
  const out = bins.map((b, i) => b.length ? { geo: compact(geo, b), mat: TONES[i] } : null).filter(Boolean);
  split.set(geo, out); return out;
}

// obj: grupo con las máquinas colocadas (las sombras falsas y las aristas no van)
export async function quickLook(obj) {
  obj.updateMatrixWorld(true);
  const root = new THREE.Group();
  obj.traverse(o => {
    if (!o.isMesh || o.userData.shadow || !o.visible) return;
    const add = (geo, mat) => { const m = new THREE.Mesh(geo, mat); m.matrixAutoUpdate = false; m.matrix.copy(o.matrixWorld); root.add(m); };
    if (o.material.name === 'inox' || o.material.vertexColors) byTone(o.geometry).forEach(p => add(p.geo, p.mat));
    else if (o.material.isMeshStandardMaterial) add(o.geometry, o.material);
  });
  root.updateMatrixWorld(true);
  const ab = await new USDZExporter().parseAsync(root, { quickLookCompatible: true });
  const url = URL.createObjectURL(new Blob([ab], { type: 'model/vnd.usdz+zip' }));
  const a = document.createElement('a'); a.rel = 'ar'; a.href = url + '#allowsContentScaling=0'; a.appendChild(document.createElement('img'));
  document.body.appendChild(a); a.click(); setTimeout(() => a.remove(), 1000);
  return url + '#allowsContentScaling=0';
}
