/* Drawing the animals: vectors, meshes, the sculptor, the twelve kinds and how they move. */
'use strict';
const PI = Math.PI;
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, mix = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, v) => { v = clamp((v - a) / (b - a), 0, 1); return v * v * (3 - 2 * v); };
const wrap = a => a - 2 * PI * Math.round(a / (2 * PI));

/* ===== vectors and column-major 4x4 matrices ===== */
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add = (a, b, s = 1) => [a[0] + b[0] * s, a[1] + b[1] * s, a[2] + b[2] * s];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], len = a => Math.hypot(a[0], a[1], a[2]);
const norm = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const mul = (a, b) => { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[r + 4] * b[c * 4 + 1] + a[r + 8] * b[c * 4 + 2] + a[r + 12] * b[c * 4 + 3]; return o; };
const at = (m, p) => [0, 1, 2].map(r => m[r] * p[0] + m[r + 4] * p[1] + m[r + 8] * p[2] + m[r + 12]);
const ONE = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1];
/** Move joint `j` to `to`, turned by yaw, then pitch (nose up), then roll (towards +z), and scaled up/down by sy. */
const turn = (j, [roll = 0, yaw = 0, pitch = 0, sy = 1] = [], to = j) => {
  const cy = Math.cos(yaw), s = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch), cr = Math.cos(roll), sr = Math.sin(roll);
  return about([cy * cp, sp, -s * cp, 0, (-cy * sp * cr + s * sr) * sy, cp * cr * sy, (s * sp * cr + cy * sr) * sy, 0, cy * sp * sr + s * cr, -cp * sr, -s * sp * sr + cy * cr, 0, 0, 0, 0, 1], j, to);
};
const about = (m, j, to) => { m[12] = m[13] = m[14] = 0; const q = at(m, j); for (let i = 0; i < 3; i++) m[12 + i] = to[i] - q[i]; return m; };
/** Shortest turn that takes direction u to v, moving joint j to `to`. */
const align = (u, v, j, to) => {
  u = norm(u); v = norm(v); const [x, y, z] = cross(u, v), c = dot(u, v), k = 1 / Math.max(1 + c, 1e-4);
  return about([x * x * k + c, x * y * k + z, x * z * k - y, 0, x * y * k - z, y * y * k + c, y * z * k + x, 0, x * z * k + y, y * z * k - x, z * z * k + c, 0, 0, 0, 0, 1], j, to);
};

/* ===== noise and colour ===== */
let seed = 7;
const rnd = (a = 1, b) => { seed = seed * 16807 % 2147483647; const r = seed / 2147483647; return b === undefined ? r * a : a + r * (b - a); };
const hash = (x, y, z) => { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(z, 2147483647 ^ 1274126177); h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
const noise = (x, y, z = 0) => {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), f = t => t * t * (3 - 2 * t), u = f(x - X), v = f(y - Y), w = f(z - Z);
  const e = k => mix(mix(hash(X, Y, k), hash(X + 1, Y, k), u), mix(hash(X, Y + 1, k), hash(X + 1, Y + 1, k), u), v);
  return mix(e(Z), e(Z + 1), w);
};
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255), blend = (a, b, t) => [0, 1, 2].map(i => mix(a[i], b[i], t)), shade = (c, s) => c.map(v => v * s);

/* ===== mesh: position, normal, colour, bones, weights ===== */
class Mesh {
  constructor() { this.v = []; this.b = []; this.i = []; }
  get n() { return this.v.length / 9; }
  vert(p, n, c, j = [0, 0, 0, 0], w = [255, 0, 0, 0]) { this.v.push(...p, ...n, ...c); this.b.push(...j, ...w); return this.n - 1; }
  tri(a, b, c, col, n = norm(cross(sub(b, a), sub(c, a)))) { this.i.push(this.vert(a, n, col), this.vert(b, n, col), this.vert(c, n, col)); }
  quad(a, b, c, d, col, n) { this.tri(a, b, c, col, n); this.tri(a, c, d, col, n); }
  box(x, y, z, w, h, d, col) {
    const p = (i, j, k) => [x + i * w / 2, y + j * h, z + k * d / 2];
    this.quad(p(-1, 1, -1), p(-1, 1, 1), p(1, 1, 1), p(1, 1, -1), col, [0, 1, 0]);
    this.quad(p(-1, 0, 1), p(1, 0, 1), p(1, 1, 1), p(-1, 1, 1), col, [0, 0, 1]); this.quad(p(1, 0, -1), p(-1, 0, -1), p(-1, 1, -1), p(1, 1, -1), col, [0, 0, -1]);
    this.quad(p(1, 0, 1), p(1, 0, -1), p(1, 1, -1), p(1, 1, 1), col, [1, 0, 0]); this.quad(p(-1, 0, -1), p(-1, 0, 1), p(-1, 1, 1), p(-1, 1, -1), col, [-1, 0, 0]);
  }
  limb(a, b, ra, rb, col, m = 7) {
    const d = norm(sub(b, a)), u = norm(cross(d, Math.abs(d[1]) > .9 ? [1, 0, 0] : [0, 1, 0])), w = cross(d, u);
    const ring = (c, r) => Array.from({ length: m }, (_, i) => { const n = add(u.map(q => q * Math.cos(i / m * 2 * PI)), w, Math.sin(i / m * 2 * PI)); return this.vert(add(c, n, r), n, shade(col, rnd(.88, 1.06))); });
    const A = ring(a, ra), B = ring(b, rb);
    for (let i = 0; i < m; i++) { const k = (i + 1) % m; this.i.push(A[i], A[k], B[k], A[i], B[k], B[i]); }
  }
  ball(c, r, col, bone = 0, m = 10) {
    const s = this.n; r = r.length ? r : [r, r, r];
    for (let i = 0; i <= m; i++) for (let k = 0; k <= m; k++) {
      const a = i / m * PI, b = k / m * 2 * PI, n = [Math.sin(a) * Math.cos(b), Math.cos(a), Math.sin(a) * Math.sin(b)];
      this.vert([c[0] + n[0] * r[0], c[1] + n[1] * r[1], c[2] + n[2] * r[2]], n, typeof col === 'function' ? col(n) : col, [bone, 0, 0, 0]);
      if (i && k) { const q = s + i * (m + 1) + k; this.i.push(q, q - 1, q - m - 1, q - 1, q - m - 2, q - m - 1); }
    }
  }
}

/* ===== sculptor: rounded limbs melted into one skin (signed distance field, then surface nets) ===== */
/** Distance from (x,y,z) to a limb from a to c, radius ra to rb, `w` times as wide as it is deep. */
const limbDist = (l, x, y, z) => {
  const { a, e, ee, ra, rb, w } = l, t = ee ? clamp(((x - a[0]) * e[0] + (y - a[1]) * e[1] + (z - a[2]) * e[2]) / ee, 0, 1) : 0;
  const qx = x - a[0] - t * e[0], qy = y - a[1] - t * e[1], qz = (z - a[2] - t * e[2]) / w, d = Math.sqrt(qx * qx + qy * qy + qz * qz), r = ra + (rb - ra) * t;
  return w === 1 ? d - r : d < 1e-6 ? -r * Math.min(1, w) : (d - r) * d / Math.sqrt(qx * qx + qy * qy + qz * qz / (w * w));
};
function sculpt(mesh, limbs, cell, paint, soft = .1, bump, swims) {
  for (const l of limbs) { l.e = sub(l.c, l.a); l.ee = dot(l.e, l.e); }
  const pad = cell * 4, reach = l => Math.max(l.ra, l.rb) * Math.max(1, l.w);
  const lo = [0, 1, 2].map(i => Math.min(...limbs.map(l => Math.min(l.a[i], l.c[i]) - reach(l))) - pad), hi = [0, 1, 2].map(i => Math.max(...limbs.map(l => Math.max(l.a[i], l.c[i]) + reach(l))) + pad);
  const N = lo.map((v, i) => Math.ceil((hi[i] - v) / cell) + 1), [nx, ny, nz] = N, sx = 1, sy = nx, sz = nx * ny, f = new Float32Array(sz * nz).fill(9);
  for (const l of limbs) {
    const m = reach(l) + Math.max(l.k, cell * 7), g = [0, 1, 2].map(i => [Math.max(0, Math.floor((Math.min(l.a[i], l.c[i]) - m - lo[i]) / cell)), Math.min(N[i] - 1, Math.ceil((Math.max(l.a[i], l.c[i]) + m - lo[i]) / cell))]);
    for (let k = g[2][0]; k <= g[2][1]; k++) for (let j = g[1][0]; j <= g[1][1]; j++) for (let i = g[0][0]; i <= g[0][1]; i++) {
      const q = i + j * sy + k * sz, d = limbDist(l, lo[0] + i * cell, lo[1] + j * cell, lo[2] + k * cell), o = f[q], h = Math.max(l.k - Math.abs(o - d), 0);
      f[q] = Math.min(o, d) - h * h / (4 * l.k);
    }
  }
  for (let k = 0, q = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++, q++) {
    if (bump && f[q] < 1) f[q] += bump(lo[0] + i * cell, lo[1] + j * cell, lo[2] + k * cell);
    if (!swims) f[q] = Math.max(f[q], -(lo[1] + j * cell)); // flat soles
  }
  const field = p => {
    const g = p.map((v, i) => clamp((v - lo[i]) / cell, 0, N[i] - 1.001)), [i, j, k] = g.map(Math.floor), u = g[0] - i, v = g[1] - j, w = g[2] - k, q = i + j * sy + k * sz;
    const e = o => mix(mix(f[o], f[o + 1], u), mix(f[o + sy], f[o + sy + 1], u), v); return mix(e(q), e(q + sz), w);
  };
  const id = new Int32Array(f.length).fill(-1), corner = [0, 1, sy, sy + 1, sz, sz + 1, sz + sy, sz + sy + 1];
  const edges = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
  for (let k = 1; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const q = i + j * sy + k * sz; let m = 0; for (let c = 0; c < 8; c++) if (f[q + corner[c]] < 0) m |= 1 << c;
    if (!m || m === 255) continue;
    let n = 0, x = 0, y = 0, z = 0;
    for (const [a, b] of edges) if ((m >> a & 1) !== (m >> b & 1)) { const u = f[q + corner[a]], t = u / (u - f[q + corner[b]]); x += mix(a & 1, b & 1, t); y += mix(a >> 1 & 1, b >> 1 & 1, t); z += mix(a >> 2, b >> 2, t); n++; }
    const p = [lo[0] + (i + x / n) * cell, lo[1] + (j + y / n) * cell, lo[2] + (k + z / n) * cell];
    const g = norm([0, 1, 2].map(a => { const s = [0, 0, 0]; s[a] = cell; return field(add(p, s)) - field(add(p, s, -1)); }));
    // bones: every limb close to this point pulls on it; colour comes from the closest one
    const pull = {}, ds = limbs.map(l => limbDist(l, ...p)), near = ds.reduce((b, d, o) => d < ds[b] ? o : b, 0);
    ds.forEach((d, o) => { const w = Math.exp(-(d - ds[near]) / (soft * .22)); if (w > .02) pull[limbs[o].b] = Math.max(pull[limbs[o].b] || 0, w); });
    const top = Object.entries(pull).sort((a, b) => b[1] - a[1]).slice(0, 4), sum = top.reduce((s, t) => s + t[1], 0);
    while (top.length < 4) top.push([0, 0]);
    const ao = .62 + .38 * clamp((field(add(p, g, cell * 2.5)) / (cell * 2.5) + field(add(p, g, cell * 6)) / (cell * 6)) / 2, 0, 1);
    id[q] = mesh.vert(p, g, shade(paint(p, g, limbs[near].tag), ao), top.map(t => +t[0]), top.map(t => Math.round(t[1] / sum * 255)));
  }
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const q = i + j * sy + k * sz, s = f[q] < 0;
    for (const [d, u, v] of [[sx, sy, sz], [sy, sz, sx], [sz, sx, sy]]) if (s !== f[q + d] < 0) {
      const a = id[q], b = id[q - u], c = id[q - u - v], e = id[q - v];
      if (a >= 0 && b >= 0 && c >= 0 && e >= 0) mesh.i.push(...(s ? [a, b, c, a, c, e] : [a, c, b, a, e, c]));
    }
  }
  return field;
}

/* ===== the animals. Metres; nose towards +x, up +y ===== */
let bare = false; // while true, animals are made without mane, tusks or antlers: see plain()
/** Skeleton + skin. `bones`: name -> [parent, joint]. Legs are solved from the feet up, see pose(). */
function species(o) {
  const names = [], bone = {}, limbs = [], skip = bare, a = { ...o, bones: names, bone, legs: [] };
  const addBone = (n, parent, joint) => { bone[n] = names.length; names.push({ n, parent: parent === null ? -1 : bone[parent], joint }); };
  const limb = (b, p, q, ra, rb = ra, { w = 1, k = o.melt, tag = 'body' } = {}) => skip && /^(mane|tusk|antler)$/.test(tag) || limbs.push({ b: bone[b], a: p, c: q, ra, rb, w, k, tag });
  const flip = p => [p[0], p[1], -p[2]];
  const both = (b, p, q, ...rest) => { limb(b + 'L', flip(p), flip(q), ...rest); limb(b + 'R', p, q, ...rest); };
  const leg = (n, parent, off, hip, knee, ankle, toe) => ['L', 'R'].forEach((s, i) => {
    const m = i ? p => p : flip; ['U', 'D', 'F'].forEach((b, k) => addBone(n + b + s, null, m([hip, knee, ankle][k])));
    a.legs.push({ n: n + s, front: n === 'front', parent: bone[parent], b: bone[n + 'U' + s], hip: m(hip), knee: m(knee), ankle: m(ankle), toe: m(toe), off: o.hops ? off : (off + i / 2) % 1 });
  });
  o.build({ addBone, limb, both, leg });
  // the coarse body comes first (for far away, shadows and portraits); the fine one takes longer and is built when it is needed
  const S = o.size || 1, big = v => v.map(q => q * S); let eyes;
  const finish = (mesh, cell) => {
    const field = sculpt(mesh, limbs, cell, o.paint, o.melt, o.bump, !!o.wave);
    // eyes sit where a line from inside the head meets the skin
    eyes ||= [-1, 1].map(s => { const d = norm([o.eye.dir[0], o.eye.dir[1], o.eye.dir[2] * s]); let t = 0; while (field(add(o.eye.from, d, t)) < 0) t += .004; const p = add(o.eye.from, d, t - o.eye.r * .45); addBone('eye' + s, 'head', p); return { p, d, b: bone['eye' + s] }; });
    for (const { p, d, b } of eyes) mesh.ball(p, o.eye.r, n => n[1] > .35 && n[0] > .1 && dot(n, d) > .75 ? [1, 1, 1] : dot(n, d) > .82 || !o.eye.iris ? rgb('#120d0a') : rgb(o.eye.iris), b);
    if (o.nose) mesh.ball(o.nose.at, o.nose.r, rgb(o.nose.col), bone.head);
    if (S !== 1) for (let i = 0; i < mesh.v.length; i += 9) for (let k = 0; k < 3; k++) mesh.v[i + k] *= S;
    return mesh;
  };
  a.low = finish(new Mesh(), o.cell * 1.5); a.fine = () => finish(new Mesh(), o.cell);
  if (S !== 1) {
    for (const b of names) b.joint = big(b.joint);
    for (const l of a.legs) for (const j of ['hip', 'knee', 'ankle', 'toe']) l[j] = big(l[j]);
    for (const n of ['speed', 'stride', 'lift', 'crouch', 'reach', 'bob', 'float', 'lie', 'swim', 'hops']) a[n] *= S;
    a.tip = big(o.tip); a.eye = { ...o.eye, from: big(o.eye.from) }; if (o.sit) a.sit = { ...o.sit, seat: o.sit.seat * S };
  }
  return a;
}

const elephantSkin = [rgb('#8f857b'), rgb('#7b7269'), rgb('#a39787')];
const elephant = () => species({
  name: 'Elephant', style: 'elephant', zoom: 58, swim: .75, float: 1.75, food: 'hay', cell: .05, melt: .3, speed: .8, stride: 1.4, duty: .72, lift: .22, flex: .4, crouch: 0.16, turnRate: .38, reach: 1.3, bob: .025, roll: .025,
  eye: { from: [1.85, 2.62, 0], dir: [.62, .12, 1], r: .05, iris: '#6b4522' }, mouth: 'trunk4', tip: [2.72, .28, 0],
  build({ addBone, limb, both, leg }) {
    addBone('body', null, [0, 1.9, 0]); addBone('hips', 'body', [-.7, 2, 0]); addBone('chest', 'body', [.5, 2, 0]);
    addBone('neck', 'chest', [1.05, 2.3, 0]); addBone('head', 'neck', [1.55, 2.55, 0]);
    const T = [[2.15, 2.42, 0], [2.47, 1.98, 0], [2.58, 1.5, 0], [2.6, 1.02, 0], [2.62, .6, 0], [2.7, .3, 0]], R = [.31, .235, .185, .15, .12, .095];
    for (let i = 0; i < 5; i++) addBone('trunk' + i, i ? 'trunk' + (i - 1) : 'head', T[i]);
    addBone('earL', 'head', [1.62, 2.6, -.42]); addBone('earR', 'head', [1.62, 2.6, .42]);
    addBone('tail0', 'hips', [-1.85, 2.4, 0]); addBone('tail1', 'tail0', [-2.02, 1.75, 0]);
    leg('hind', 'hips', 0, [-1.15, 1.8, .42], [-.98, 1.05, .43], [-1.18, .36, .43], [-1.12, 0, .43]);
    leg('front', 'chest', .75, [.92, 1.8, .42], [.84, 1.12, .43], [.9, .4, .43], [.94, 0, .43]);
    limb('hips', [-1.15, 2.02, 0], [-.5, 2.12, 0], .72, .84, { w: .84 }); limb('body', [-.5, 1.93, 0], [.5, 1.86, 0], .9, .88, { w: .88 });
    limb('chest', [.4, 2.02, 0], [.98, 2.16, 0], .82, .7, { w: .8 }); limb('neck', [1, 2.3, 0], [1.6, 2.55, 0], .6, .5, { w: .85 });
    limb('head', [1.72, 2.62, 0], [1.98, 2.8, 0], .5, .37); limb('head', [1.85, 2.45, 0], [2.08, 2.42, 0], .42, .34); limb('head', [1.85, 2.12, 0], [2.2, 1.95, 0], .24, .1, { k: .15 });
    for (let i = 0; i < 5; i++) limb('trunk' + i, T[i], T[i + 1], R[i], R[i + 1], { k: .12, tag: 'trunk' });
    both('ear', [1.52, 2.74, .52], [1.1, 2.52, .98], .42, .6, { w: .12, k: .1, tag: 'ear' }); both('ear', [1.26, 2.3, .9], [1.3, 1.82, .84], .46, .18, { w: .13, k: .12, tag: 'ear' });
    limb('tail0', [-1.78, 2.4, 0], [-2.02, 1.75, 0], .1, .06, { k: .1 }); limb('tail1', [-2.02, 1.75, 0], [-2.04, 1.25, 0], .055, .045, { k: .05 }); limb('tail1', [-2.04, 1.2, 0], [-2.04, 1, 0], .07, .06, { k: .05, tag: 'tuft' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .22, tag: 'leg' };
      limb('hindU' + s, p(-1.12, 1.75, .36), p(-.98, 1.05, .43), .5, .31, O); limb('hindD' + s, p(-.98, 1.05, .43), p(-1.18, .36, .43), .3, .22, O); limb('hindF' + s, p(-1.17, .34, .43), p(-1.12, .1, .43), .23, .27, O);
      limb('frontU' + s, p(.9, 1.8, .38), p(.84, 1.12, .43), .44, .29, O); limb('frontD' + s, p(.84, 1.12, .43), p(.9, .4, .43), .28, .22, O); limb('frontF' + s, p(.9, .36, .43), p(.94, .1, .43), .23, .28, O);
      limb('head', p(2.1, 2.2, .24), p(2.42, 1.8, .36), .085, .075, { k: .04, tag: 'tusk' }); limb('head', p(2.42, 1.8, .36), p(2.86, 1.72, .36), .075, .035, { k: .04, tag: 'tusk' });
    }
  },
  paint([x, y, z], n, tag) {
    if (tag === 'tusk') return rgb('#f4ead2'); if (tag === 'tuft') return rgb('#38302b');
    const [a, b, c] = elephantSkin, folds = tag === 'trunk' ? Math.sin((x * .5 - y) * 48) : tag === 'leg' ? noise(x * 3, y * 13, z * 3) * 2 - 1 : noise(x * 9, y * 4, z * 5) * 2 - 1;
    let s = blend(blend(a, c, smooth(.35, .75, noise(x * 1.7, y * 1.7, z * 1.7))), b, smooth(-.1, .9, folds) * .75);
    if (tag === 'ear') s = blend(s, rgb('#a98678'), .28 * smooth(.45, .8, noise(x * 3, y * 3, z * 3)));
    s = blend(rgb('#a2825f'), s, .45 + .55 * smooth(0, 1.1, y)); // dust from the ground up
    if (y < .15 && y > .015 && n[0] > .25 && Math.sin(Math.atan2(n[2], n[0]) * 7) > -.2) s = rgb('#d3c4a8');
    return s;
  },
});

const cat = o => species({
  style: 'quad', zoom: 128, food: 'meat', lie: .405, dip: .07, bend: [.75, 0, -.22], rest: [.72, 0, -.62], tails: 4, tailRest: [0, -.75, .62, .5], cell: .021, melt: .12, speed: .75, stride: 0.86, duty: .64, lift: .1, flex: 1, crouch: 0.047, turnRate: 1.1, reach: .6, bob: .012, roll: .02,
  eye: { from: [.82, .885, 0], dir: [.9, .22, .55], r: .021, iris: '#d9a521' }, nose: { at: [1.052, .853, 0], r: [.02, .018, .028], col: '#c66f66' }, mouth: 'head', tip: [1.05, .79, 0],
  build({ addBone, limb: put, leg }) {
    const slim = o.slim || 1, bushy = o.bushy || 1, limb = (b, p, q, ra, rb, e) => { const f = b === 'head' ? 1 : b.startsWith('tail') ? bushy : slim; put(b, p, q, ra * f, rb * f, e); };
    addBone('body', null, [0, .65, 0]); addBone('hips', 'body', [-.28, .68, 0]); addBone('chest', 'body', [.16, .66, 0]);
    addBone('neck', 'chest', [.48, .72, 0]); addBone('head', 'neck', [.74, .84, 0]);
    const T = o.stub ? [[-.78, .72, 0], [-.83, .69, 0], [-.87, .65, 0], [-.9, .61, 0], [-.92, .57, 0]] : [[-.78, .72, 0], [-.98, .52, 0], [-1.17, .34, 0], [-1.36, .32, 0], [-1.5, .42, 0]];
    for (let i = 0; i < 4; i++) addBone('tail' + i, i ? 'tail' + (i - 1) : 'hips', T[i]);
    leg('hind', 'hips', 0, [-.6, .64, .11], [-.44, .4, .13], [-.7, .22, .125], [-.6, 0, .125]);
    leg('front', 'chest', .75, [.42, .6, .11], [.33, .38, .125], [.4, .15, .12], [.46, 0, .12]);
    limb('hips', [-.6, .69, 0], [-.25, .69, 0], .185, .19, { w: .82 }); limb('body', [-.28, .665, 0], [.16, .65, 0], .19, .21, { w: .85 }); limb('chest', [.14, .66, 0], [.46, .67, 0], .225, .2, { w: .84 });
    limb('neck', [.46, .72, 0], [.74, .84, 0], .175, .145, { w: .95 }); limb('head', [.8, .885, 0], [.86, .885, 0], .148, .13); limb('head', [.9, .845, 0], [.99, .835, 0], .088, .07, { k: .06, w: 1.1, tag: 'muzzle' }); limb('head', [.88, .785, 0], [.97, .775, 0], .06, .045, { k: .05, tag: 'chin' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .09, tag: 'leg' };
      limb('head', p(.8, .82, .08), p(.8, .82, .08), .105, .105, { k: .06 }); limb('head', p(.755, 1.01, .095), p(.75, 1.045, .11), .055, .04, { k: .03, tag: 'earcap' });
      limb('hindU' + s, p(-.6, .64, .08), p(-.46, .41, .13), .165, .09, O); limb('hindD' + s, p(-.44, .4, .13), p(-.7, .22, .125), .082, .05, O); limb('hindF' + s, p(-.7, .22, .125), p(-.61, .06, .125), .05, .05, O); limb('hindF' + s, p(-.61, .05, .125), p(-.53, .045, .125), .062, .055, { k: .04, w: 1.15, tag: 'paw' });
      limb('frontU' + s, p(.42, .61, .085), p(.34, .39, .125), .14, .082, O); limb('frontD' + s, p(.33, .38, .125), p(.4, .15, .12), .08, .057, O); limb('frontF' + s, p(.4, .15, .12), p(.43, .06, .12), .056, .056, O); limb('frontF' + s, p(.43, .05, .12), p(.51, .045, .12), .068, .06, { k: .04, w: 1.15, tag: 'paw' });
    }
    for (let i = 0; i < 4; i++) limb('tail' + i, T[i], T[i + 1], .05 - i * .003, .047 - i * .003, { k: .04, tag: 'tail' });
    if (o.more) o.more(limb);
  }, ...o,
});
const tiger = () => cat({
  name: 'Tiger', swim: .7, float: .64, swimNeck: [.1, 0, .05],
  paint([x, y, z], n, tag) {
    const Z = Math.abs(z), black = rgb('#1a1411'), white = rgb('#f6ecda'), wob = noise(x * 9 + 40, y * 6, z * 6 + 9) - .5;
    let c = blend(rgb('#dd7a22'), rgb('#b9540f'), smooth(.2, 1, n[1]) * .7);
    if (tag === 'tail') { const s = ((x * 1.0 + wob * .03) / .085 % 1 + 1) % 1; return x < -1.45 || s < .36 ? black : blend(c, white, smooth(0, -.8, n[1])); }
    if (tag === 'earcap') return n[0] > .25 ? blend(white, rgb('#d9a07c'), .3) : y > 1.03 ? black : Z > .1 && n[0] < -.2 ? white : black;
    if (tag === 'chin') return white;
    if (tag === 'muzzle') return x > .93 && y < .865 ? (Math.abs(y - .815) < .009 && x > .95 ? rgb('#4a2b20') : white) : c;
    const inner = tag === 'leg' && n[2] * Math.sign(z) < -.35, belly = smooth(-.35, -.85, n[1]);
    if (x > .72) { // face: white brows and cheeks, black bars
      const cheek = smooth(.885, .84, y) * smooth(.05, .11, Z), brow = smooth(.035, .015, Math.hypot(y - .955, (Z - .065) * .8)) * (n[0] > .3);
      c = blend(c, white, Math.max(cheek, brow, belly));
      const bars = y > .93 && Math.sin((x + Z * .5) * 105) > .35 && Z < .1, ruff = Z > .1 && Math.sin((x * .8 - y * .5) * 90 + wob * 3) > .5, lid = Math.abs(y - .925) < .008 && Z > .035 && Z < .1 && n[0] > .3;
      return bars || ruff || lid ? black : c;
    }
    c = blend(c, white, Math.max(belly, inner ? .75 : 0, tag === 'paw' ? .7 * smooth(-.56, -.5, x < 0 ? x : x - 1.02) : 0));
    if (tag === 'paw') return c;
    if (tag === 'leg' && y < .5) { const s = ((y + x * .35 + wob * .05) / .088 % 1 + 1) % 1, hind = x < 0; return s < (hind ? .3 : inner ? .24 : .1) && y > .1 ? black : c; }
    const s = ((x + .16 * (y - .65) * Math.sin(x * 7) + wob * .055) / .094 % 1 + 1) % 1, taper = .4 * smooth(-.75, .55, n[1]) + .1, gap = noise(x * 5, y * 9, z * 3 + 30) > .74;
    return s < taper * (x > .25 ? .62 : 1) && !gap ? black : c;
  },
});

const penguin = () => species({
  name: 'Penguin', style: 'bird', zoom: 200, swim: 1.3, float: .25, food: 'fish', cell: .0165, melt: .08, speed: .26, stride: 0.24, duty: .6, lift: .035, flex: .8, crouch: 0.011, turnRate: 1.5, reach: .16, bob: .008, roll: .13, upright: true,
  eye: { from: [.045, 1.02, 0], dir: [.45, .15, 1], r: .0125 }, mouth: 'head', tip: [.25, .985, 0],
  build({ addBone, limb, both, leg }) {
    addBone('body', null, [0, .24, 0]); addBone('neck', 'body', [0, .8, 0]); addBone('head', 'neck', [.02, .95, 0]);
    addBone('wingL', 'body', [0, .78, -.15]); addBone('wingR', 'body', [0, .78, .15]); addBone('tail', 'body', [-.13, .2, 0]);
    leg('hind', 'body', 0, [0, .26, .085], [.035, .17, .088], [-.015, .075, .09], [.02, 0, .09]);
    limb('body', [.0, .34, 0], [-.01, .7, 0], .195, .165, { w: 1.02 }); limb('body', [.045, .4, 0], [.05, .62, 0], .185, .14); limb('neck', [0, .76, 0], [.02, .95, 0], .14, .09); limb('head', [.035, 1.01, 0], [.055, 1.01, 0], .088, .082, { k: .06 });
    limb('head', [.12, 1.005, 0], [.25, .98, 0], .026, .011, { k: .03, tag: 'bill' }); limb('tail', [-.13, .2, 0], [-.25, .075, 0], .07, .03, { w: 1.4, tag: 'back' });
    both('wing', [-.01, .77, .165], [-.035, .56, .225], .062, .066, { w: .36, k: .035, tag: 'wing' }); both('wing', [-.035, .56, .225], [-.06, .37, .245], .064, .03, { w: .36, k: .03, tag: 'wing' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z];
      limb('hindU' + s, p(0, .26, .08), p(.035, .17, .088), .09, .07); limb('hindD' + s, p(.035, .17, .088), p(-.015, .08, .09), .06, .045, { tag: 'foot', k: .04 });
      for (const q of [-.035, 0, .035]) limb('hindF' + s, p(-.02, .04, .09), p(.12, .022, .09 + q), .036, .021, { tag: 'foot', k: .03 });
    }
  },
  paint([x, y, z], n, tag) {
    const Z = Math.abs(z), black = rgb('#1b1d25'), slate = rgb('#4a5568'), white = rgb('#f8f5ea');
    if (tag === 'bill') return y < .98 && x > .13 ? rgb('#e2795a') : black; if (tag === 'foot') return rgb('#2b2a2e');
    const back = blend(slate, black, .25 + .5 * noise(x * 22, y * 22, z * 22));
    if (tag === 'wing') return n[2] * Math.sign(z) > -.75 ? back : white; if (tag === 'back') return black;
    if (y > .93) return Z > .052 && x < .045 && y < 1.02 ? rgb('#ffb42e') : black;
    if (y > .8) { const ear = smooth(.0, .5, n[0] + .35); return x < -.02 && n[0] < -.15 ? back : blend(black, blend(rgb('#ffd257'), rgb('#ffb42e'), smooth(.82, .93, y)), ear); }
    const edge = n[0] + .12 - .35 * smooth(.45, .75, y);
    return edge < -.12 ? back : edge < .06 ? black : blend(white, rgb('#ffe08a'), smooth(.6, .82, y));
  },
});

const lion = () => cat({
  name: 'Lion', size: 1.12,
  more(limb) {
    const M = { k: .05, tag: 'mane' }; limb('neck', [.5, .74, 0], [.68, .87, 0], .235, .215, M); limb('chest', [.5, .55, 0], [.56, .64, 0], .17, .19, M); limb('head', [.73, .93, 0], [.75, .88, 0], .175, .17, M);
    limb('tail3', [-1.47, .4, 0], [-1.54, .45, 0], .06, .045, { k: .03, tag: 'tuft' });
  },
  bump: bare ? () => 0 : (x, y, z) => x > .28 && x < .8 && Math.hypot(y - .8, z) > .13 ? (noise(x * 14, y * 14, z * 14) - .5) * .05 * smooth(.28, .4, x) : 0,
  paint([x, y, z], n, tag) {
    const Z = Math.abs(z), sand = blend(rgb('#d9a95e'), rgb('#b9843f'), smooth(.2, 1, n[1]) * .6), cream = rgb('#f0dcb4');
    if (tag === 'tuft') return rgb('#3b2417'); if (tag === 'tail') return sand;
    if (tag === 'earcap') return n[0] > .25 ? cream : rgb('#7a4d26'); if (tag === 'chin') return cream;
    if (tag === 'muzzle') return x > .93 && y < .865 ? (Math.abs(y - .815) < .009 && x > .95 ? rgb('#4a2b20') : cream) : sand;
    if (tag === 'mane' && !(x > .87 && Z < .1)) return blend(blend(rgb('#8a4a1c'), rgb('#b8702c'), noise(x * 16, y * 7, z * 16)), rgb('#3f2314'), smooth(.62, .48, x) * .8 + smooth(.62, .45, y) * .4);
    if (x > .72) return Math.abs(y - .925) < .008 && Z > .035 && Z < .1 ? rgb('#3b2417') : blend(sand, cream, Math.max(smooth(.87, .83, y), smooth(.035, .015, Math.hypot(y - .95, Z - .06)) * .7));
    return blend(sand, cream, Math.max(smooth(-.3, -.85, n[1]) * .8, tag === 'leg' && n[2] * Math.sign(z) < -.35 ? .45 : 0));
  },
});

/** Horse-like legs: the front "knee" bends forward, the hock backward. */
const horse = o => species({
  style: 'quad', zoom: 100, eatY: .24, food: 'hay', foodSize: .8, cell: .026, melt: .14, speed: 1.05, stride: 1.1, duty: .64, lift: .13, flex: 1, crouch: 0.062, turnRate: .9, reach: .78, bob: .015, roll: .012, bend: [.62, .18, -.1], rest: [.35, .15, .1], tails: 2, swish: true, tailRest: [0, 0],
  eye: { from: [1, 1.575, 0], dir: [.3, .25, 1], r: .026 }, mouth: 'head', tip: [1.3, 1.29, 0],
  build({ addBone, limb: put, leg }) {
    addBone('body', null, [0, 1.05, 0]); addBone('hips', 'body', [-.3, 1.1, 0]); addBone('chest', 'body', [.2, 1.08, 0]); const [N, dx, dy] = o.neck || [[.72, 1.42, 0], 0, 0], Q = ([x, y, z]) => [x + dx, y + dy, z], slim = o.slim || 1, limb = (b, p, q, ra, rb, e) => b === 'head' ? put(b, Q(p), Q(q), ra, rb, e) : put(b, p, q, ra * slim, rb * slim, e);
    addBone('neck', 'chest', [.52, 1.2, 0]); addBone('neck1', 'neck', N); addBone('head', 'neck1', Q([.9, 1.62, 0]));
    addBone('tail0', 'hips', [-.87, 1.2, 0]); addBone('tail1', 'tail0', [-.95, .95, 0]);
    leg('hind', 'hips', 0, [-.56, 1.02, .13], [-.7, .5, .13], [-.65, .12, .13], [-.61, 0, .13]); leg('front', 'chest', .75, [.42, .98, .12], [.45, .46, .125], [.42, .12, .125], [.46, 0, .125]);
    limb('hips', [-.6, 1.09, 0], [-.3, 1.1, 0], .27, .285, { w: .85 }); limb('body', [-.3, 1.04, 0], [.22, 1.02, 0], .3, .29, { w: .87 }); limb('chest', [.2, 1.05, 0], [.5, 1.1, 0], .285, .22, { w: .8 });
    limb('neck', [.5, 1.2, 0], N, .2, .155, { w: .72 }); limb('neck1', N, Q([.9, 1.62, 0]), .15, .12, { w: .75 }); if (o.hump) { limb('body', [-.14, 1.24, 0], [-.1, 1.6, 0], .3, .13, { k: .14, w: .7, tag: 'hump' }); limb('chest', [.3, .95, 0], [.45, 1, 0], .22, .2); } limb('head', [.94, 1.62, 0], [1.2, 1.4, 0], .115, .078, { w: .85, k: .07 }); limb('head', [1.2, 1.4, 0], [1.27, 1.34, 0], .074, .066, { k: .04 });
    if (o.moose) { limb('head', [1.2, 1.41, 0], [1.31, 1.29, 0], .1, .088, { k: .05, tag: 'muzzle' }); limb('neck1', [.84, 1.42, 0], [.86, 1.24, 0], .05, .035, { k: .05, tag: 'mane' }); limb('chest', [.15, 1.3, 0], [.4, 1.3, 0], .17, .15, { k: .14 }); }
    if (!o.antlers && !o.plain) { limb('neck', [.48, 1.44, 0], [.68, 1.64, 0], .05, .06, { w: .55, k: .03, tag: 'mane' }); limb('neck1', [.68, 1.64, 0], [.88, 1.79, 0], .06, .05, { w: .55, k: .03, tag: 'mane' }); }
    if (o.antlers) limb('tail0', [-.84, 1.2, 0], [-.92, 1.1, 0], .05, .04, { k: .04, tag: 'tail' }); else limb('tail0', [-.86, 1.2, 0], [-.95, .95, 0], .035, .028, { k: .04, tag: 'tail' }); if (!o.antlers) limb('tail1', [-.95, .95, 0], [-.97, .6, 0], .035, .05, { k: .03, tag: 'tuft' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .08, tag: 'leg' }, H = { k: .02, tag: 'hoof' };
      limb('head', p(.9, 1.72, .06), p(.88, o.hump ? 1.78 : 1.86, .085), .042, .024, { w: .7, k: .03, tag: 'ear' });
      limb('hindU' + s, p(-.56, 1, .1), p(-.69, .52, .13), .21, .07, O); limb('hindD' + s, p(-.7, .5, .13), p(-.65, .13, .13), .062, .042, O); limb('hindF' + s, p(-.65, .12, .13), p(-.62, .06, .13), .042, .05, H);
      limb('frontU' + s, p(.42, .96, .1), p(.45, .47, .125), .15, .058, O); limb('frontD' + s, p(.45, .46, .125), p(.42, .13, .125), .054, .04, O); limb('frontF' + s, p(.42, .12, .125), p(.45, .06, .125), .04, .05, H);
      if (o.straight) limb('head', p(.93, 1.74, .045), p(.36, 2.5, .11), .034, .02, { k: .015, tag: 'horn' });
      if (o.moose) { const A = { k: .03, tag: 'antler' }, B = (a, b, c, d) => limb('head', p(...a), p(...b), c, d, A); B([.9, 1.74, .05], [.86, 1.84, .26], .036, .04); B([.86, 1.84, .26], [.78, 2.02, .52], .05, .075); B([.74, 1.9, .34], [.6, 2.02, .56], .06, .065); for (const [a, b] of [[[.8, 2, .5], [.92, 2.2, .56]], [[.78, 2.03, .54], [.8, 2.26, .66]], [[.7, 2.04, .56], [.66, 2.26, .7]], [[.6, 2.03, .57], [.5, 2.2, .7]], [[.86, 1.86, .28], [1.04, 1.98, .34]]]) B(a, b, .032, .02); }
      else if (o.antlers) { const A = { k: .02, tag: 'antler' }, B = (a, b, c, d) => limb('head', p(...a), p(...b), c, d, A); B([.9, 1.72, .05], [.74, 2, .2], .036, .034); B([.74, 2, .2], [.86, 2.34, .3], .034, .03); B([.86, 2.34, .3], [1.04, 2.44, .24], .03, .026); B([.76, 2.05, .21], [.62, 2.2, .24], .03, .026); B([.84, 2.28, .28], [.72, 2.44, .32], .03, .026); B([.88, 1.78, .06], [1.08, 1.9, .1], .032, .028); }
    }
  },
  ...o,
});
const zebra = () => horse({
  name: 'Zebra',
  paint([x, y, z], n, tag) {
    const black = rgb('#1c1a1d'), white = rgb('#f7f3ea'), wob = noise(x * 6, y * 6, z * 4) - .5, on = (v, step, part) => ((v / step % 1) + 1) % 1 < part ? black : white;
    if (tag === 'hoof' || tag === 'tuft') return black; if (tag === 'ear') return n[0] > .3 ? white : y > 1.83 ? black : white;
    if (x > 1.19 - (y - 1.38) * .4 && x > 1.13) return blend(black, rgb('#5a4a45'), .3);
    if (tag === 'tail') return on(y, .06, .45); if (tag === 'mane') return on(x * .7 + y * .72 + wob * .02, .088, .5);
    if (x > .86 && y > 1.3) return on(x * .75 - y * .66 + Math.abs(z) * .5 + wob * .03, .047, .5);
    if (tag === 'leg' && y < .82) return on(y + wob * .03, .078, .5);
    if (n[1] < -.75) return white;
    if (y > 1.28 && x > .45) return on(x * .66 + y * .75 + wob * .03, .092, .52);
    const tilt = smooth(-.1, -.75, x); return on(x * (1 - tilt * .55) - (y - 1.1) * tilt * .85 + wob * .05, .112, .5);
  },
});

/** How deep a point lies inside its patch of a cracked pattern: 0 on a crack. */
const patches = (x, y, z) => { const [a, b] = cells(x, y, z); return b - a; };
/** Distances to the closest and second closest of many scattered dots. */
const cells = (x, y, z) => {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); let a = 9, b = 9;
  for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (let k = -1; k < 2; k++) { const u = X + i, v = Y + j, w = Z + k, d = Math.hypot(u + .15 + .7 * hash(u, v, w) - x, v + .15 + .7 * hash(v, w, u + 50) - y, w + .15 + .7 * hash(w, u, v + 90) - z); if (d < a) { b = a; a = d; } else if (d < b) b = d; }
  return [a, b];
};
const giraffe = () => species({
  name: 'Giraffe', style: 'quad', zoom: 50, food: 'leaves', cell: .044, melt: .2, speed: 1.15, stride: 1.9, duty: .66, lift: .26, flex: .9, crouch: 0.083, turnRate: .5, reach: 1.15, bob: .03, roll: .012, bend: [.5, .3, .1], rest: [.12, .1, .25], tails: 2, swish: true, tailRest: [0, 0], eatY: 3.15,
  eye: { from: [1.42, 4.36, 0], dir: [.3, .2, 1], r: .042 }, mouth: 'head', tip: [1.86, 4.02, 0],
  build({ addBone, limb, leg }) {
    addBone('body', null, [0, 2.3, 0]); addBone('hips', 'body', [-.35, 2.3, 0]); addBone('chest', 'body', [.15, 2.4, 0]); addBone('neck', 'chest', [.6, 2.75, 0]); addBone('neck1', 'neck', [1, 3.55, 0]); addBone('head', 'neck1', [1.3, 4.28, 0]);
    addBone('tail0', 'hips', [-1, 2.4, 0]); addBone('tail1', 'tail0', [-1.07, 1.85, 0]);
    leg('hind', 'hips', 0, [-.62, 2.1, .18], [-.78, 1.1, .19], [-.7, .2, .19], [-.65, 0, .19]); leg('front', 'chest', .75, [.45, 2.2, .18], [.48, 1.12, .19], [.45, .2, .19], [.5, 0, .19]);
    limb('hips', [-.66, 2.24, 0], [-.35, 2.3, 0], .37, .4, { w: .82 }); limb('body', [-.3, 2.26, 0], [.2, 2.34, 0], .41, .45, { w: .82 }); limb('chest', [.2, 2.42, 0], [.5, 2.55, 0], .43, .34, { w: .74 });
    limb('neck', [.52, 2.7, 0], [1, 3.55, 0], .29, .18, { w: .72 }); limb('neck1', [1, 3.55, 0], [1.3, 4.28, 0], .175, .13, { w: .8 }); limb('head', [1.36, 4.37, 0], [1.66, 4.18, 0], .155, .1, { w: .88, k: .08 }); limb('head', [1.66, 4.18, 0], [1.8, 4.09, 0], .095, .085, { k: .05 });
    limb('tail0', [-1, 2.4, 0], [-1.07, 1.85, 0], .05, .035, { k: .05 }); limb('tail1', [-1.07, 1.85, 0], [-1.08, 1.6, 0], .035, .035, { k: .04 }); limb('tail1', [-1.08, 1.55, 0], [-1.08, 1.25, 0], .055, .07, { k: .04, tag: 'tuft' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .1, tag: 'leg' }, H = { k: .03, tag: 'hoof' };
      limb('head', p(1.32, 4.46, .06), p(1.27, 4.7, .075), .042, .05, { k: .03, tag: 'horn' }); limb('head', p(1.27, 4.42, .13), p(1.15, 4.47, .32), .055, .035, { k: .04, tag: 'ear' });
      limb('hindU' + s, p(-.62, 2.08, .14), p(-.77, 1.12, .19), .27, .1, O); limb('hindD' + s, p(-.78, 1.1, .19), p(-.7, .21, .19), .092, .062, O); limb('hindF' + s, p(-.7, .2, .19), p(-.66, .09, .19), .062, .085, H);
      limb('frontU' + s, p(.45, 2.18, .14), p(.48, 1.13, .19), .23, .09, O); limb('frontD' + s, p(.48, 1.12, .19), p(.45, .21, .19), .085, .06, O); limb('frontF' + s, p(.45, .2, .19), p(.49, .09, .19), .06, .085, H);
    }
  },
  paint([x, y, z], n, tag) {
    const cream = rgb('#f3e2b8'), brown = blend(rgb('#a8642a'), rgb('#8a4a1f'), noise(x * 2, y * 2, z * 2));
    if (tag === 'hoof') return y > .16 ? cream : rgb('#4a3a2e'); if (tag === 'tuft') return rgb('#2a1c14'); if (tag === 'horn') return y > 4.62 ? rgb('#2a1c14') : cream; if (tag === 'ear') return cream;
    if (y > 4 && x > 1.2) return x > 1.68 ? rgb('#cdb48a') : blend(cream, rgb('#c08a4c'), .55 * smooth(-.2, .6, n[1]));
    if (y > 2.8 && x < 1.35 && n[0] < -.55 && Math.abs(z) < .06) return rgb('#7a4420'); // short mane
    if (y < .95) return cream; const f = y > 2.75 ? 4.6 : tag === 'leg' && y < 1.9 ? 6 : 3.4, d = patches(x * f, y * f, z * f) + smooth(1.5, .95, y) * -.25 - smooth(-.4, -.9, n[1]) * .3;
    return d > .13 ? brown : cream;
  },
});

const heavy = o => species({
  style: 'quad', food: 'leaves', foodSize: .55, cell: .024, melt: .13, speed: .7, stride: 0.69, duty: .66, lift: .09, flex: .9, crouch: 0.032, turnRate: 1, reach: .6, bob: .01, roll: .02, lie: .33, dip: .05, bend: [.6, 0, .2], rest: [.3, 0, -.1], tails: 1, tailRest: [0],
  eye: { from: [.8, .85, 0], dir: [.45, .2, 1], r: .019 }, mouth: 'head', tip: [1.09, .55, 0],
  build({ addBone, limb, leg }) {
    addBone('body', null, [0, .72, 0]); addBone('hips', 'body', [-.25, .74, 0]); addBone('chest', 'body', [.15, .7, 0]); addBone('neck', 'chest', [.42, .76, 0]); addBone('head', 'neck', [.66, .84, 0]); addBone('tail0', 'hips', [-.83, .78, 0]);
    leg('hind', 'hips', 0, [-.5, .62, .13], [-.6, .33, .14], [-.55, .1, .14], [-.49, 0, .14]); leg('front', 'chest', .75, [.34, .6, .13], [.35, .32, .14], [.33, .1, .14], [.39, 0, .14]);
    limb('hips', [-.55, .73, 0], [-.25, .77, 0], .285, .3, { w: .88 }); limb('body', [-.25, .72, 0], [.15, .69, 0], .31, .3, { w: .92 }); limb('chest', [.12, .69, 0], [.38, .69, 0], .3, .24, { w: .85 }); limb('neck', [.4, .75, 0], [.68, .84, 0], .22, .16, { w: .8 });
    if (o.hippo) { limb('body', [-.5, .66, 0], [.25, .64, 0], .35, .35, { w: 1.02 }); limb('head', [.68, .84, 0], [.92, .74, 0], .19, .15, { k: .08 }); limb('head', [1.02, .68, 0], [1.13, .62, 0], .155, .15, { k: .07, w: 1.3, tag: 'muzzle' }); for (const z of [-1, 1]) { limb('head', [.83, .97, z * .1], [.84, .98, z * .1], .045, .04, { k: .04 }); limb('head', [1.17, .77, z * .09], [1.18, .78, z * .09], .035, .03, { k: .04, tag: 'muzzle' }); } }
    else if (o.bison) { limb('chest', [.12, .93, 0], [.36, .88, 0], .25, .22, { k: .16, w: .8, tag: 'wool' }); limb('neck', [.42, .74, 0], [.66, .7, 0], .25, .2, { w: .85, tag: 'wool' }); limb('head', [.72, .7, 0], [.93, .52, 0], .18, .1, { k: .07, tag: 'wool' }); limb('head', [.93, .52, 0], [1, .46, 0], .095, .08, { k: .04, tag: 'muzzle' }); limb('head', [.84, .5, 0], [.8, .28, 0], .085, .035, { k: .06, tag: 'wool' }); for (const z of [-1, 1]) { limb('head', [.69, .82, z * .12], [.68, .88, z * .25], .052, .044, { k: .02, tag: 'horn' }); limb('head', [.68, .88, z * .25], [.7, 1.05, z * .23], .044, .018, { k: .02, tag: 'horn' }); } }
    else if (o.horns) { limb('head', [.7, .84, 0], [.98, .68, 0], .17, .115, { k: .08 }); limb('head', [.98, .67, 0], [1.08, .6, 0], .1, .092, { k: .05, w: 1.25, tag: 'muzzle' }); limb('head', [1.06, .72, 0], [1.13, .86, 0], .062, .034, { k: .03, tag: 'horn' }); limb('head', [1.13, .86, 0], [1.12, 1.03, 0], .034, .016, { k: .03, tag: 'horn' }); limb('head', [.93, .8, 0], [.95, .93, 0], .045, .016, { k: .03, tag: 'horn' }); limb('chest', [.2, .86, 0], [.32, .88, 0], .16, .14); }
    else if (o.capy) { limb('head', [.7, .88, 0], [.95, .84, 0], .17, .15, { w: .85, k: .08 }); limb('head', [.98, .8, 0], [1.08, .78, 0], .145, .14, { w: .8, k: .05, tag: 'muzzle' }); }
    else if (o.ant) { limb('head', [.68, .84, 0], [.92, .74, 0], .12, .075, { k: .07 }); limb('head', [.92, .74, 0], [1.38, .54, 0], .072, .036, { k: .05, tag: 'muzzle' }); limb('tail0', [-.85, .8, 0], [-1.3, .82, 0], .15, .23, { w: .4, k: .1, tag: 'tail' }); limb('tail0', [-1.3, .8, 0], [-1.85, .42, 0], .25, .13, { w: .4, k: .1, tag: 'tail' }); }
    else {limb('head', [.72, .86, 0], [.92, .77, 0], .145, .095, { w: .85, k: .08 }); limb('head', [.92, .78, 0], [1.05, .7, 0], .078, .055, { k: .05 }); limb('head', [1.05, .7, 0], [1.09, .6, 0], .052, .042, { k: .03 }); limb('head', [.86, .7, 0], [.98, .64, 0], .06, .04, { k: .05 }); }
    limb('tail0', [-.82, .78, 0], [-.88, .7, 0], .035, .025);
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .08, tag: 'leg' }; limb('head', p(...(o.bison ? [.6, .78, .17] : [.67, .97, .09])), p(...(o.bison ? [.56, .76, .26] : [.65, 1.05, .115])), .05, .04, { w: .7, k: .03, tag: 'ear' });
      limb('hindU' + s, p(-.5, .62, .1), p(-.6, .34, .14), .19, .085, O); limb('hindD' + s, p(-.6, .33, .14), p(-.55, .11, .14), .08, .06, O); limb('hindF' + s, p(-.55, .09, .14), p(-.5, .05, .14), .062, .068, O);
      limb('frontU' + s, p(.34, .6, .1), p(.35, .33, .14), .15, .08, O); limb('frontD' + s, p(.35, .32, .14), p(.33, .11, .14), .076, .058, O); limb('frontF' + s, p(.33, .09, .14), p(.38, .05, .14), .06, .068, O);
    }
  },
  ...o,
});
const tapir = () => heavy({
  name: 'Tapir', zoom: 118, swim: .6, float: .66, swimNeck: [.12, 0, .22],
  paint([x, y, z], n, tag) {
    if (tag === 'ear' && y > 1.045) return rgb('#f4f1ec'); if (tag === 'leg' && y < .06 && n[0] > .3 && Math.sin(z * 150) > -.2) return rgb('#8b8078');
    const wob = (noise(x * 7, y * 7, z * 7) - .5) * .07, saddle = x + wob < .1 - (y - .7) * .25 && x + wob > -.95 && y + wob > .47 && !(tag === 'leg' && y < .55);
    return saddle ? blend(rgb('#efece6'), rgb('#c9c5be'), noise(x * 5, y * 5, z * 5) * .7) : blend(rgb('#232329'), rgb('#3c3b42'), noise(x * 8, y * 8, z * 8));
  },
});

/** One flat-footed bear in polar bear size; `o` slims, shortens and paints it. `back`: how far the head sits back. */
const bear = ({ slim = 1, back = 0, skull = 1, snout = 1, ear = .05, tail = [], ...o }) => species({
  style: 'quad', cell: .034, melt: .18, speed: .95, stride: 1.1, duty: .66, lift: .13, flex: .7, crouch: 0.047, turnRate: .8, reach: .85, bob: .018, roll: .035, lie: .5, dip: .1, bend: [.7, 0, .05], rest: [.5, 0, -.35], tails: tail.length ? tail.length - 1 : 0, tailRest: [0, -.5, .1, 0],
  eye: { from: [1.1 - back, 1.15, 0], dir: [1, .28, .5], r: .027 }, nose: { at: [1.16 - back + .27 * snout, 1.075, 0], r: [.04, .035, .045], col: '#1d1a1a' }, mouth: 'head', tip: [1.16 - back + .27 * snout, .98, 0], ...o,
  build({ addBone, limb, leg }) {
    const B = back, w = slim;
    addBone('body', null, [0, .9, 0]); addBone('hips', 'body', [-.25, .95, 0]); addBone('chest', 'body', [.25, .92, 0]); addBone('neck', 'chest', [.62 - B * .3, 1, 0]); addBone('head', 'neck', [.98 - B, 1.1, 0]);
    for (let i = 0; i + 1 < tail.length; i++) addBone('tail' + i, i ? 'tail' + (i - 1) : 'hips', tail[i]);
    leg('hind', 'hips', 0, [-.55, .82, .2], [-.4, .47, .22], [-.6, .13, .21], [-.45, 0, .21]); leg('front', 'chest', .75, [.5, .85, .2], [.42, .5, .21], [.48, .13, .21], [.58, 0, .21]);
    limb('hips', [-.58, .92, 0], [-.2, .96, 0], .4 * w, .4 * w, { w: .86 }); limb('body', [-.22, .88, 0], [.25, .87, 0], .41 * w, .39 * w, { w: .92 }); limb('chest', [.22, .9, 0], [.55, .96, 0], .38 * w, .33 * w, { w: .88 }); limb('neck', [.55, 1, 0], [1 - B, 1.1, 0], .28 * w, .2 * Math.max(1, skull * .95));
    limb('head', [1.06 - B, 1.15, 0], [1.12 - B, 1.14, 0], .19 * skull, .17 * skull, { w: 1.06 }); limb('head', [1.16 - B, 1.08, 0], [1.16 - B + .2 * snout, 1.045, 0], .11 * skull ** .5, .08, { k: .08, tag: 'muzzle' });
    for (let i = 0; i + 1 < tail.length; i++) limb('tail' + i, tail[i], tail[i + 1], .13, i === tail.length - 2 ? .08 : .14, { k: .08, tag: 'tail' }); if (!tail.length) limb('hips', [-.93 * w ** .3, .98, 0], [-1 * w ** .3, .92, 0], .07, .06);
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .12, tag: 'leg' }, P = { k: .06, w: 1.1, tag: 'paw' }, top = 1.15 + .165 * skull;
      limb('head', p(1.01 - B, top, .115 * skull), p(1 - B, top + ear * 1.1, .14 * skull), ear, ear * .85, { k: .03, tag: 'ear' });
      limb('hindU' + s, p(-.55, .8, .16), p(-.41, .48, .22), .27 * w, .165 * w, O); limb('hindD' + s, p(-.4, .47, .22), p(-.6, .14, .21), .155 * w, .1, O); limb('hindF' + s, p(-.6, .09, .21), p(-.4, .07, .21), .095, .092, P);
      limb('frontU' + s, p(.5, .85, .16), p(.43, .51, .21), .25 * w, .15 * w, O); limb('frontD' + s, p(.42, .5, .21), p(.48, .14, .21), .145 * w, .11, O); limb('frontF' + s, p(.48, .08, .21), p(.63, .07, .21), .1, .095, P);
    }
  },
});
const claws = (x, y, z, n) => y < .09 && n[0] > .55 && Math.sin((Math.abs(z) - .21) * 110) > .2;
const polarBear = () => bear({
  name: 'Polar bear', zoom: 84, swim: .9, float: .88, swimNeck: [.16, 0, .06], food: 'fish', foodSize: 2.2,
  paint([x, y, z], n, tag) { if (claws(x, y, z, n)) return rgb('#2b2624'); if (tag === 'ear' && n[0] > .5) return rgb('#b9a98f'); return blend(blend(rgb('#fbf7ea'), rgb('#e6d9b8'), noise(x * 4, y * 6, z * 4) * .8), rgb('#d9c79c'), smooth(-.1, -.9, n[1]) * .5); },
});
const panda = () => bear({
  name: 'Panda', zoom: 108, size: .72, slim: 1.08, back: .16, skull: 1.42, snout: .72, ear: .085, food: 'bamboo', sit: { lean: 1.05, seat: .45, legs: .62 }, eye: { from: [.94, 1.15, 0], dir: [1, .22, .52], r: .03 },
  paint([x, y, z], n, tag) {
    const black = blend(rgb('#1f1d20'), rgb('#36333a'), noise(x * 7, y * 7, z * 7)), white = blend(rgb('#faf7ef'), rgb('#e2dccd'), noise(x * 4, y * 4, z * 4) * .8), Z = Math.abs(z);
    if (tag === 'ear' || tag === 'leg' || tag === 'paw') return black; if (x > .7 && y > .95) return n[0] > .2 && Math.hypot((y - 1.17 + (Z - .11) * .7) * 1, (Z - .12) * 1.15) < .062 ? black : white;
    return x > .2 + (noise(y * 6, z * 6) - .5) * .08 && x < .62 ? black : white;
  },
});
const redPanda = () => bear({
  name: 'Red panda', climb: true, zoom: 170, size: .4, slim: .82, back: .2, skull: 1.3, snout: .62, ear: .105, food: 'bamboo', foodSize: .5, sit: { lean: .95, seat: .36, legs: .55 }, eye: { from: [.9, 1.15, 0], dir: [1, .16, .5], r: .034 }, speed: 1.5, stride: .97, turnRate: 1.6,
  tail: [[-.86, .98, 0], [-1.2, .8, 0], [-1.55, .66, 0], [-1.9, .62, 0], [-2.2, .68, 0]],
  paint([x, y, z], n, tag) {
    const rust = blend(rgb('#b5481c'), rgb('#d2672a'), noise(x * 6, y * 9, z * 6)), dark = blend(rgb('#22140f'), rgb('#3a221a'), noise(x * 7, y * 7, z * 7)), white = rgb('#f8efe2'), Z = Math.abs(z);
    if (tag === 'tail') return ((x * 4.4 % 1) + 1) % 1 < .45 ? rgb('#e09a5a') : rust; if (tag === 'leg' || tag === 'paw') return dark; if (tag === 'ear') return n[0] > .1 ? white : rust;
    if (tag === 'muzzle') return white; if (x > .66 && y > .92) return n[0] > .1 && (Math.hypot(y - 1.3, Z - .12) < .055 || y < 1.13 && Z > .13) ? white : n[0] > .1 && Math.abs(Z - .115 - (1.17 - y) * .2) < .028 && y < 1.17 ? rgb('#8a3413') : rust;
    return blend(rust, dark, smooth(.1, -.4, n[1]));
  },
});

const ape = o => species({
  style: 'quad', food: 'fruit', cell: .023, melt: .1, speed: .55, stride: 0.63, duty: .66, lift: .1, flex: .5, crouch: 0.028, turnRate: 1.1, reach: .42, bob: .015, roll: .05, rest: [.2, 0, .2], tails: 0, tailRest: [], sit: { lean: .75, seat: .2, legs: .5 }, sleepSit: true,
  eye: { from: [.42, 1.1, 0], dir: [1, .16, .4], r: .016 }, mouth: 'head', tip: [.6, 1.0, 0],
  build({ addBone, limb, leg }) {
    addBone('body', null, [0, .68, 0]); addBone('hips', 'body', [-.22, .55, 0]); addBone('chest', 'body', [.05, .78, 0]); addBone('neck', 'chest', [.24, .95, 0]); addBone('head', 'neck', [.34, 1.05, 0]);
    leg('hind', 'hips', 0, [-.28, .44, .13], [-.12, .29, .21], [-.27, .09, .18], [-.18, 0, .18]); leg('front', 'chest', .75, [.16, .88, .21], [.13, .5, .29], [.27, .12, .27], [.31, 0, .27]);
    limb('hips', [-.27, .5, 0], [-.15, .58, 0], .19, .215); limb('body', [-.15, .6, 0], [.05, .74, 0], .235, .25, { w: 1.02 }); limb('chest', [.05, .76, 0], [.17, .88, 0], .25, .215, { w: 1.08 }); limb('neck', [.2, .94, 0], [.34, 1.03, 0], .17, .135);
    limb('head', [.38, 1.13, 0], [.42, 1.1, 0], .135, .125, { k: .06 }); limb('head', [.5, 1.03, 0], [.54, 1.02, 0], .078, .066, { k: .05, w: 1.15, tag: 'face' }); if (o.crest) { limb('head', [.32, 1.18, 0], [.36, 1.25, 0], .1, .055, { k: .07 }); limb('chest', [.1, .9, 0], [.16, .92, 0], .2, .2, { w: 1.25 }); } else limb('neck', [.38, .93, 0], [.42, .9, 0], .1, .06, { tag: 'hair' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .07, tag: 'leg' };
      if (!o.crest) limb('head', p(.45, 1.13, .13), p(.46, 1.03, .13), .062, .062, { k: .03, tag: 'pad' });
      limb('hindU' + s, p(-.27, .45, .11), p(-.13, .3, .2), .14, .095, O); limb('hindD' + s, p(-.12, .29, .21), p(-.27, .1, .18), .088, .055, O); limb('hindF' + s, p(-.27, .05, .18), p(-.13, .035, .18), .05, .04, { k: .03, w: 1.2, tag: 'hand' });
      limb('frontU' + s, p(.15, .88, .17), p(.13, .51, .28), .125, .09, O); limb('frontD' + s, p(.13, .5, .29), p(.27, .14, .27), .09, .058, O); limb('frontF' + s, p(.27, .11, .27), p(.32, .045, .27), .048, .052, { k: .03, w: 1.15, tag: 'hand' });
    }
  },
  ...o,
});
const orangutan = () => ape({
  name: 'Orangutan', zoom: 142, climb: true,
  bump: (x, y, z) => (x > .44 && y > .95 ? 0 : (noise(x * 20, y * 5, z * 20) - .5) * .035 * smooth(.08, .2, y)),
  paint([x, y, z], n, tag) {
    const skin = blend(rgb('#4a3a35'), rgb('#6d564c'), noise(x * 12, y * 12, z * 12)), hair = blend(rgb('#a8431a'), rgb('#dd7a32'), smooth(.25, .75, noise(x * 20, y * 4.5, z * 20)));
    if (tag === 'hand' || tag === 'pad') return skin; if (tag === 'face') return Math.abs(y - .985) < .009 && x > .55 ? rgb('#2a1c19') : blend(skin, rgb('#a98a78'), .5);
    if (x > .46 && y > .98 && y < 1.17 && n[0] > .35) return blend(skin, rgb('#a98a78'), .2); return shade(hair, .8 + .2 * smooth(-.6, .5, n[1]));
  },
});

const lizard = o => species({
  style: 'quad', food: 'meat', foodSize: 1.1, cell: .022, melt: .08, speed: .55, stride: 0.55, duty: .66, lift: .07, flex: .6, crouch: 0.02, turnRate: 1, reach: .5, bob: .006, roll: .02, lie: .12, dip: .02, bend: [.55, 0, .25], rest: [.35, 0, -.25], sway: .2, tails: 5, tailRest: [-.2, -.05, .1, .05, .05],
  eye: { from: [.8, .455, 0], dir: [.3, .5, 1], r: .015, iris: '#8a6a2a' }, mouth: 'head', tip: [1.06, .37, 0],
  build({ addBone, limb, leg }) {
    addBone('body', null, [0, .3, 0]); addBone('hips', 'body', [-.12, .31, 0]); addBone('chest', 'body', [.1, .31, 0]); addBone('neck', 'chest', [.44, .33, 0]); addBone('head', 'neck', [.72, .42, 0]);
    const T = [[-.5, .29, 0], [-.8, .21, 0], [-1.1, .13, 0], [-1.4, .08, 0], [-1.68, .055, 0], [-1.95, .04, 0]].map(([x, y]) => [-.5 + (x + .5) * (o.tailLong || 1), y, 0]), R = [.115, .09, .066, .046, .03, .016].map(v => v * (o.tailThick || 1)), wide = o.legs || 1; for (let i = 0; i < 5; i++) addBone('tail' + i, i ? 'tail' + (i - 1) : 'hips', T[i]);
    leg('hind', 'hips', 0, [-.36, .28, .11], [-.24, .3, .32], [-.4, .07, .35], [-.31, 0, .37]); leg('front', 'chest', .75, [.32, .29, .11], [.24, .29, .31], [.33, .07, .34], [.41, 0, .36]);
    limb('hips', [-.42, .3, 0], [-.15, .31, 0], .13, .155, { w: 1.1 }); limb('body', [-.18, .3, 0], [.12, .3, 0], .165, .165, { w: 1.18 }); limb('chest', [.1, .305, 0], [.42, .33, 0], .162, .125, { w: 1.05 }); limb('neck', [.42, .33, 0], [.72, .42, 0], .118, .085, { w: 1.05 });
    if (o.shell) limb('head', [.76, .46, 0], [.87, .445, 0], .088, .074, { w: 1.05, k: .05 });
    else if (o.croc) { limb('head', [.74, .42, 0], [.9, .4, 0], .095, .08, { w: 1.35, k: .05 }); limb('head', [.9, .395, 0], [1.3, .375, 0], .072, .048, { w: 1.5, k: .04 }); limb('head', [1.3, .39, 0], [1.33, .39, 0], .056, .05, { w: 1.4, k: .03 }); for (const s of [-1, 1]) limb('head', [.8, .5, s * .065], [.82, .5, s * .065], .034, .03, { k: .03 }); const top = [[.4, .46], [.24, .475], [.08, .475], [-.08, .47], [-.24, .46], [-.4, .43]]; for (const s of [-1, 1]) { for (const [x, y] of top) limb(x > .05 ? 'chest' : x > -.12 ? 'body' : 'hips', [x, y, s * .055], [x - .05, y + .012, s * .055], .024, .014, { k: .015, tag: 'scute' }); for (let i = 0; i < 5; i++) for (const f of [.2, .7]) limb('tail' + i, [mix(T[i][0], T[i + 1][0], f), mix(T[i][1], T[i + 1][1], f) + mix(R[i], R[i + 1], f) * .95, s * .02], [mix(T[i][0], T[i + 1][0], f) - .05, mix(T[i][1], T[i + 1][1], f) + mix(R[i], R[i + 1], f) + .02, s * .02], .022, .012, { k: .015, tag: 'scute' }); } }
    else limb('head', [.76, .435, 0], [1, .405, 0], .082, .055, { w: 1.15, k: .05 });
    if (o.shell) { limb('body', [-.2, .43, 0], [.12, .43, 0], .3, .3, { w: 1.22, k: .02, tag: 'shell' }); limb('body', [-.3, .3, 0], [.22, .3, 0], .2, .2, { w: 1.95, k: .03, tag: 'rim' }); } for (let i = 0; i < 5; i++) limb('tail' + i, T[i], T[i + 1], R[i], R[i + 1], { w: .85, tag: 'tail' });
    for (const s of ['L', 'R']) {
      const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], O = { k: .05, tag: 'leg' };
      for (const [n, H, K, A, F] of [['hind', [-.36, .28, .1], [-.24, .3, .32], [-.4, .07, .35], [-.36, .035, .36]], ['front', [.32, .29, .1], [.24, .29, .31], [.33, .07, .34], [.36, .035, .35]]]) { limb(n + 'U' + s, p(...H), p(...K), .1 * wide, .072 * wide, O); limb(n + 'D' + s, p(...K), p(...A), .068 * wide, .045 * wide, O); for (const q of [-.045, 0, .045]) limb(n + 'F' + s, p(...F), p(F[0] + .115, .016, F[2] + q * 1.3), .036 * wide, .014 * wide, { k: .02, tag: 'claw' }); }
    }
  },
  ...o,
});
const komodo = () => lizard({
  name: 'Komodo dragon', swim: .75, float: .24, swimNeck: [.12, 0, .05],
  bump: (x, y, z) => (noise(x * 26, y * 26, z * 26) - .5) * .014,
  paint([x, y, z], n, tag) { if (tag === 'claw' && y < .03 && n[0] > .2) return rgb('#25201b'); const sc = noise(x * 34, y * 34, z * 34), c = blend(rgb('#5c5446'), rgb('#8b7f66'), smooth(.3, .7, sc)); return x > .7 && Math.abs(y - .392) < .008 ? rgb('#2e2820') : blend(blend(c, rgb('#a98d62'), smooth(.68, .95, x) * .5), rgb('#b3a586'), smooth(0, -.8, n[1]) * .6); },
});

/* ===== more animals from the same bodies ===== */
/** Paint for spotted cats: face, ears and belly are shared, `spot(x, y, z)` gives the colour of a mark or nothing. */
const spotted = (coat, back, pale, mark, extra) => ([x, y, z], n, tag) => {
  const Z = Math.abs(z), base = blend(rgb(coat), rgb(back), smooth(.2, 1, n[1]) * .6), white = rgb(pale), black = rgb('#1d1613');
  if (tag === 'earcap') return n[0] > .25 ? white : y > 1.02 ? black : base; if (tag === 'chin') return white;
  if (tag === 'muzzle') return x > .93 && y < .865 ? (Math.abs(y - .815) < .009 && x > .95 ? rgb('#4a2b20') : white) : base;
  const e = extra?.(x, y, Z); if (e) return rgb(e); if (tag === 'tail' && x < -1.4) return black;
  const c = blend(base, white, Math.max(smooth(-.35, -.85, n[1]), tag === 'leg' && n[2] * Math.sign(z) < -.35 ? .6 : 0, x > .72 ? smooth(.87, .83, y) : 0));
  if (x > .72) return cells(x * 26, y * 26, z * 26)[0] < .3 && y > .9 ? black : Math.abs(y - .925) < .008 && Z > .035 && Z < .1 ? black : c;
  if (tag === 'paw') return c; const m = mark(x, y, z, tag, c); return m || c;
};
const solid = (f, big) => (x, y, z, tag) => cells(x * f, y * f, z * f)[0] < big ? rgb('#1d1613') : null;
/** Rings with a darker middle; small solid spots on legs and tail. */
const rings = (f, ink, fill) => (x, y, z, tag, c) => { if (tag === 'leg' && y < .5 || tag === 'tail') return cells(x * 19, y * 19, z * 19)[0] < .33 ? rgb(ink) : null; const a = cells(x * f, y * f, z * f)[0], gap = noise(x * 30, y * 30, z * 30) > .7; return a > .22 && a < .4 && !gap ? rgb(ink) : a <= .22 ? blend(c, rgb(fill), .55) : null; };
const cheetah = () => cat({ name: 'Cheetah', slim: .84, speed: .95, stride: .96, turnRate: 1.2, paint: spotted('#dcab62', '#c48f45', '#f6ead2', solid(16, .3), (x, y, Z) => x > .9 && x < 1.03 && y < .9 && y > .8 && Math.abs(Z - .055 - (.9 - y) * .1) < .011 ? '#1d1613' : null) });
const jaguar = () => cat({ name: 'Jaguar', slim: 1.1, swim: .7, float: .64, swimNeck: [.1, 0, .05], paint: spotted('#dd9f45', '#c07f2c', '#f6e8cb', rings(9, '#1d1613', '#a8641f')) });
const snowLeopard = () => cat({ name: 'Snow leopard', slim: 1.02, bushy: 1.6, size: .92, paint: spotted('#d6d2c9', '#bdb8ae', '#fbfaf6', rings(7.5, '#4b4845', '#9a958c')) });
const canine = o => cat({
  slim: .9, bushy: 1.7, size: .95, stride: .84, nose: { at: [1.17, .85, 0], r: [.022, .02, .026], col: '#1b1818' }, tip: [1.15, .79, 0], eye: { from: [.82, .885, 0], dir: [.9, .24, .5], r: .018, iris: '#d9a521' },
  more(limb) { limb('head', [.95, .845, 0], [1.12, .83, 0], .068, .05, { k: .05, tag: 'muzzle' }); limb('neck', [.5, .74, 0], [.7, .83, 0], .22, .17, { k: .08 }); for (const s of [-1, 1]) limb('head', [.76, 1, .08 * s], [.74, 1.13, .1 * s], .052, .02, { k: .03, tag: 'earcap' }); },
  bump: (x, y, z) => (noise(x * 24, y * 12, z * 24) - .5) * .022 * smooth(.2, .45, y),
  ...o,
});
const wolf = () => canine({
  name: 'Grey wolf',
  paint([x, y, z], n, tag) {
    const Z = Math.abs(z), f = noise(x * 18, y * 9, z * 18), grey = blend(rgb('#77736e'), rgb('#a39d93'), f), dark = blend(rgb('#3f3c3b'), rgb('#6a6561'), f), pale = rgb('#e6dfd0'); if (tag === 'earcap') return n[0] > .3 ? pale : dark; if (tag === 'chin') return pale; if (tag === 'tail') return x < -1.38 ? dark : blend(grey, dark, smooth(.2, .9, n[1]));
    if (x > .72) return tag === 'muzzle' ? n[1] > .5 ? grey : pale : blend(grey, pale, smooth(.89, .85, y) * smooth(.03, .09, Z)); return blend(blend(grey, dark, smooth(.35, .95, n[1])), pale, Math.max(smooth(-.2, -.8, n[1]), tag === 'leg' && y < .5 ? .55 : 0));
  },
});
const brownBear = () => bear({
  name: 'Brown bear', zoom: 90, size: .88, slim: 1.02, back: .1, skull: 1.14, snout: .92, ear: .072, swim: .9, float: .88, swimNeck: [.16, 0, .06], food: 'fish', foodSize: 2, bump: (x, y, z) => (noise(x * 14, y * 7, z * 14) - .5) * .05 * smooth(.3, .6, y) * smooth(1, .8, x),
  paint([x, y, z], n, tag) { if (claws(x, y, z, n)) return rgb('#1c1512'); const c = blend(rgb('#5a3a22'), rgb('#8b6038'), noise(x * 12, y * 6, z * 12)); return tag === 'muzzle' ? blend(c, rgb('#b98d5e'), .6) : tag === 'paw' || tag === 'leg' && y < .4 ? blend(c, rgb('#2f1f15'), .6) : tag === 'ear' && n[0] > .4 ? rgb('#4a2f1c') : c; },
});
const gorilla = () => ape({
  name: 'Gorilla', zoom: 96, size: 1.42, crest: true, food: 'leaves', bump: (x, y, z) => (x > .44 && y > .95 ? 0 : (noise(x * 22, y * 9, z * 22) - .5) * .02 * smooth(.08, .2, y)),
  paint([x, y, z], n, tag) { const skin = blend(rgb('#26211f'), rgb('#3d3532'), noise(x * 12, y * 12, z * 12)), fur = blend(rgb('#1f1e21'), rgb('#3a393d'), noise(x * 20, y * 7, z * 20)); if (tag === 'hand') return skin; if (tag === 'face') return Math.abs(y - .985) < .009 && x > .55 ? rgb('#0f0c0b') : blend(skin, rgb('#5c514c'), .4); if (x > .46 && y > .98 && y < 1.17 && n[0] > .35) return blend(skin, rgb('#5c514c'), .25); return blend(fur, rgb('#a7a5a2'), tag === 'leg' ? 0 : smooth(.12, -.05, x) * smooth(.1, .6, n[1] - n[0] * .5) * .85); },
});
const rhino = () => heavy({
  name: 'White rhino', zoom: 66, size: 1.72, horns: true, food: 'hay', foodSize: .7, cell: .024, speed: .62, stride: .64, turnRate: .7, eye: { from: [.8, .8, 0], dir: [.35, .1, 1], r: .014 }, tip: [1.12, .52, 0], dip: .04, bend: [.4, 0, .3], bump: (x, y, z) => (noise(x * 9, y * 9, z * 9) - .5) * .02,
  paint([x, y, z], n, tag) { if (tag === 'horn') return blend(rgb('#6d6358'), rgb('#a59a89'), smooth(.8, 1, y)); if (tag === 'leg' && y < .06 && n[0] > .3 && Math.sin(z * 150) > -.2) return rgb('#b5a995'); const c = blend(rgb('#87817a'), rgb('#aaa399'), noise(x * 6, y * 6, z * 6)); return blend(shade(c, x > .1 && x < .13 || x > -.42 && x < -.39 ? .8 : 1), rgb('#9a7f5e'), smooth(.45, .05, y) * .5); },
});
const reindeer = () => horse({
  name: 'Reindeer', zoom: 104, size: .8, antlers: true, tails: 1, tailRest: [0], stride: 1.06, bump: (x, y, z) => (x > .3 && x < .85 && y > .8 ? (noise(x * 18, y * 9, z * 18) - .5) * .05 : 0),
  paint([x, y, z], n, tag) { const c = blend(rgb('#6b5341'), rgb('#8d7157'), noise(x * 8, y * 8, z * 8)), pale = rgb('#e9e1d2'); if (tag === 'antler') return blend(rgb('#8a7354'), rgb('#cdb890'), smooth(2, 2.4, y)); if (tag === 'hoof') return rgb('#25201d'); if (tag === 'tail') return pale; if (x > 1.2) return rgb('#4a3a30'); if (x > .4 && x < .92 && y > .85) return blend(pale, c, smooth(.75, .95, x) + (tag === 'leg' ? 1 : 0)); if (tag === 'leg' && y < .8) return y < .22 ? pale : blend(c, rgb('#4a392c'), .6); return blend(c, pale, smooth(-.3, -.8, n[1]) * .8); },
});
/** Tall birds: two long legs, a long neck. The visible "knee" is really the heel, so it bends backwards. */
const wader = o => species({
  style: 'quad', duty: .6, flex: 1, tails: 1, tailRest: [0], mouth: 'head',
  build({ addBone, limb, leg }) {
    const { hip, body, neck, neck1, head } = o.shape, [bx, by, br] = body, up = (a, b) => [a, b, 0]; addBone('body', null, up(0, by)); addBone('hips', 'body', up(bx - .05, by)); addBone('chest', 'body', up(bx + .05, by)); addBone('neck', 'chest', up(...neck)); addBone('neck1', 'neck', up(...neck1)); addBone('head', 'neck1', up(...head)); addBone('tail0', 'hips', up(bx - br * 1.7, by + br * .3));
    const [hx, hy, hz] = hip, knee = [hx - hy * .1, hy * .54, hz], ankle = [hx + .01, hy * .08, hz], toe = [hx + hy * .08, 0, hz]; leg('hind', 'hips', 0, hip, knee, ankle, toe);
    limb('hips', up(bx - br * .9, by), up(bx, by), br * .85, br, { w: .95 }); limb('chest', up(bx, by), up(bx + br * .8, by + br * .15), br, br * .72, { w: .9 }); limb('tail0', up(bx - br * 1.5, by + br * .3), up(bx - br * 2.5, by + br * .05), br * .5, br * .22, { tag: 'plume' });
    const [n, m] = o.thin; limb('neck', up(bx + br * 1, by + br * .3), up(...neck), n * 1.6, n * 1.3); limb('neck', up(...neck), up(...neck1), n * 1.2, n); limb('neck1', up(...neck1), up(...head), n, n * .92); limb('head', up(head[0] + m * .3, head[1] + m * .5), up(head[0] + m * .9, head[1] + m * .45), m, m * .82, { k: .03 }); o.bill(limb, head);
    for (const s of ['L', 'R']) { const z = s === 'L' ? -1 : 1, p = ([x, y, q]) => [x, y, q * z], L = { k: .03, tag: 'leg' }, t = o.leg; limb('hips', [bx + br * .75, by + br * .15, z * br * .72], [bx - br * 1.25, by - br * .05, z * br * .8], br * .5, br * .3, { w: .6, k: .03, tag: 'wing' }); limb('hindU' + s, p(hip), p(knee), t * o.thigh, t * 1.15, { k: .04, tag: 'thigh' }); limb('hindD' + s, p(knee), p(ankle), t * 1.1, t * .85, L); for (const q of [-1, 1]) limb('hindF' + s, p([ankle[0], hy * .04, hz]), p([toe[0] + hy * .07, t * .5, hz + q * hy * .04]), t * .8, t * .5, L); }
  },
  ...o,
});
const ostrich = () => wader({
  name: 'Ostrich', cell: .021, melt: .07, speed: 1.15, stride: 1.25, lift: .14, crouch: .05, turnRate: 1.2, reach: .55, bob: .02, roll: .015, food: 'hay', foodSize: .5, lie: .92, dip: .36, eatY: .14, bend: [1, .3, -.25], rest: [.2, .1, .1],
  shape: { hip: [0, 1.2, .15], body: [-.05, 1.36, .3], neck: [.36, 1.42], neck1: [.54, 1.9], head: [.6, 2.36] }, thin: [.048, .072], leg: .042, thigh: 3, eye: { from: [.65, 2.41, 0], dir: [.3, .25, 1], r: .02 }, tip: [.85, 2.35, 0], bump: (x, y, z) => (y > 1 && y < 1.75 && x < .4 ? (noise(x * 16, y * 16, z * 16) - .5) * .045 : 0),
  bill(limb, [x, y]) { limb('head', [x + .1, y + .025, 0], [x + .24, y - .005, 0], .04, .02, { w: 1.5, k: .02, tag: 'bill' }); },
  paint([x, y, z], n, tag) { const pink = blend(rgb('#d9a08a'), rgb('#e8bba6'), noise(x * 12, y * 12, z * 12)); if (tag === 'bill') return rgb('#b98f6a'); if (tag === 'leg' || tag === 'thigh') return pink; if (tag === 'plume') return rgb('#f3efe6'); const black = blend(rgb('#17161a'), rgb('#38353a'), noise(x * 14, y * 14, z * 14)); return tag === 'wing' ? x < -.32 ? rgb('#f3efe6') : black : x > .3 ? blend(rgb('#b9a493'), rgb('#d8c6b6'), noise(x * 20, y * 20, z * 20)) : black; },
});
const flamingo = () => wader({
  name: 'Flamingo', cell: .0125, melt: .035, speed: .5, stride: .5, lift: .09, crouch: .02, turnRate: 1.5, reach: .25, bob: .008, roll: .015, food: 'fish', foodSize: .7, lie: .48, dip: .3, eatY: .06, bend: [1.1, .1, -.1], rest: [.5, -.5, -.2],
  shape: { hip: [0, .7, .055], body: [-.03, .78, .13], neck: [.19, .87], neck1: [.29, 1.14], head: [.21, 1.44] }, thin: [.025, .038], leg: .017, thigh: 2.2, eye: { from: [.235, 1.465, 0], dir: [.2, .2, 1], r: .009, iris: '#f0d23c' }, tip: [.365, 1.38, 0],
  bill(limb, [x, y]) { limb('head', [x + .055, y + .012, 0], [x + .115, y - .005, 0], .022, .02, { k: .015, tag: 'bill' }); limb('head', [x + .115, y - .005, 0], [x + .15, y - .06, 0], .02, .01, { k: .015, tag: 'bill' }); },
  paint([x, y, z], n, tag) { if (tag === 'bill') return y < 1.415 ? rgb('#1d1a1c') : rgb('#f6d9d2'); if (tag === 'leg' || tag === 'thigh' && y < .6) return y > .33 && y < .43 ? rgb('#c8516a') : rgb('#ee8fa0'); const c = blend(rgb('#f58ea0'), rgb('#fbb6bd'), noise(x * 26, y * 26, z * 26)); return tag === 'wing' ? x < -.2 ? rgb('#2a2024') : blend(c, rgb('#ee5f78'), .55) : tag === 'plume' ? rgb('#ee6f86') : c; },
});
const hippo = () => heavy({
  name: 'Hippopotamus', hippo: true, size: 1.6, food: 'hay', foodSize: .7, cell: .024, speed: .55, stride: .6, turnRate: .75, swim: .5, float: .62, swimNeck: [.16, 0, .1], eye: { from: [.83, .95, 0], dir: [.25, .3, 1], r: .015 }, tip: [1.2, .48, 0], dip: .06, bend: [.45, 0, .3], bump: (x, y, z) => (noise(x * 8, y * 8, z * 8) - .5) * .016,
  paint([x, y, z], n, tag) { if (tag === 'leg' && y < .06 && n[0] > .3 && Math.sin(z * 150) > -.2) return rgb('#4a3c3c'); const c = blend(rgb('#6f5f63'), rgb('#8f7b7d'), noise(x * 6, y * 6, z * 6)), pink = rgb('#cf9a92'); if (x > 1.02 && Math.abs(y - .56) < .012) return rgb('#4a3437'); if (tag === 'ear' && n[0] > .3) return pink; return blend(c, pink, tag === 'muzzle' ? .4 + .3 * smooth(.7, .5, y) : smooth(-.2, -.9, n[1]) * .7); },
});
const bison = () => heavy({
  name: 'Bison', bison: true, size: 1.65, food: 'hay', foodSize: .6, cell: .024, speed: .65, stride: .66, turnRate: .85, eye: { from: [.83, .62, 0], dir: [.35, .1, 1], r: .022 }, tip: [1.03, .4, 0], dip: .02, bend: [.35, 0, .25], bump: (x, y, z) => (noise(x * 18, y * 12, z * 18) - .5) * (x > .05 ? .055 : .015) * smooth(.12, .3, y),
  paint([x, y, z], n, tag) { if (tag === 'horn') return y > .97 ? rgb('#1b1715') : blend(rgb('#5b5046'), rgb('#8a7c69'), smooth(.8, .95, y)); if (tag === 'muzzle') return rgb('#1f1917'); if (tag === 'leg' && y < .07) return rgb('#1b1715'); const f = noise(x * 14, y * 9, z * 14), wool = blend(rgb('#3a2517'), rgb('#5b3b24'), f), coat = blend(rgb('#6b4527'), rgb('#8d6038'), f); return tag === 'wool' && x > .55 ? blend(wool, rgb('#24170f'), .5) : blend(coat, wool, tag === 'leg' && x < 0 ? .5 : smooth(-.12, .12, x)); },
});
const moose = () => horse({
  name: 'Moose', size: 1.22, antlers: true, moose: true, tails: 1, tailRest: [0], stride: 1.12, speed: .95, tip: [1.34, 1.2, 0], bump: (x, y, z) => (x > .1 && x < .85 && y > .8 ? (noise(x * 14, y * 9, z * 14) - .5) * .035 : 0),
  paint([x, y, z], n, tag) { if (tag === 'antler') return blend(rgb('#8a6b46'), rgb('#d3bb8c'), smooth(1.95, 2.2, y)); if (tag === 'hoof') return rgb('#1f1a17'); const c = blend(rgb('#3a2a20'), rgb('#5a4130'), noise(x * 8, y * 8, z * 8)); if (tag === 'leg' && y < .75) return blend(rgb('#a59784'), rgb('#c4b7a2'), noise(x * 10, y * 10, z * 10)); return tag === 'muzzle' ? blend(c, rgb('#8a7560'), .45) : c; },
});
const crocodile = () => lizard({
  name: 'Crocodile', croc: true, size: 1.35, swim: .75, float: .3, swimNeck: [.02, 0, .02], food: 'fish', foodSize: 2, tailThick: 1.25, legs: .9, speed: .4, stride: .5, eye: { from: [.81, .5, 0], dir: [.2, .35, 1], r: .015, iris: '#c9b03a' }, tip: [1.3, .34, 0], bend: [.45, 0, .1], bump: (x, y, z) => (noise(x * 22, y * 22, z * 22) - .5) * .018,
  paint([x, y, z], n, tag) { if (tag === 'claw' && y < .03 && n[0] > .2) return rgb('#25201b'); if (x > .84 && Math.abs(y - .352) < .009) return rgb('#e9e2c4'); const c = blend(rgb('#4a5a35'), rgb('#76824f'), noise(x * 16, y * 16, z * 16)); return tag === 'scute' ? rgb('#35412a') : blend(tag === 'tail' && Math.sin(x * 16) > .5 ? shade(c, .7) : c, rgb('#d9d3a4'), smooth(-.1, -.7, n[1]) * .9); },
});
const tortoise = () => lizard({
  name: 'Giant tortoise', shell: true, size: 1.15, tailLong: .16, tailThick: .5, legs: 1.45, sway: .02, food: 'leaves', speed: .2, stride: .3, turnRate: .4, lie: .1, tip: [.94, .4, 0], eye: { from: [.85, .475, 0], dir: [.4, .3, 1], r: .015 },
  paint([x, y, z], n, tag) { if (tag === 'claw' && y < .03 && n[0] > .2) return rgb('#25201b'); if (tag === 'shell' || tag === 'rim') { const [a, b] = cells(x * 5.2, y * 5.2, z * 5.2), c = blend(rgb('#5a4a30'), rgb('#8d7748'), smooth(.45, .05, a)); return tag === 'rim' ? Math.sin(Math.atan2(z, x) * 24) > .8 ? rgb('#3a2f20') : rgb('#6d5a38') : b - a < .07 ? rgb('#33291c') : c; } const c = blend(rgb('#6a6457'), rgb('#8d8672'), noise(x * 30, y * 30, z * 30)); return x > .84 && Math.abs(y - .425) < .008 ? rgb('#2e2820') : c; },
});
const arcticFox = () => canine({
  name: 'Arctic fox', size: .56, slim: .84, bushy: 2.4, cell: .023, speed: .95, stride: .82, zoom: 200, foodSize: .6,
  paint([x, y, z], n, tag) { if (tag === 'earcap' && n[0] > .3) return rgb('#d8cfca'); return blend(rgb('#e4e9ef'), rgb('#ffffff'), noise(x * 14, y * 8, z * 14)); },
});

/* ===== balls ===== */
const ballOf = t => t.ball ||= { x: centre(t)[0], z: centre(t)[1], vx: 0, vz: 0, spin: 0, turn: 0 };
/** Roll a ball for a moment. `home` is that of an animal in the pen, so that the ball stays where they can get it. It bounces off the fence and off whatever stands in the way. */
function roll(t, home, dt) {
  const b = ballOf(t), v = Math.hypot(b.vx, b.vz), inside = home.can(b.x, b.z); if (v < .03 && inside) return; const x = b.x + b.vx * dt, z = b.z + b.vz * dt;
  if (inside && !home.can(x, b.z)) b.vx *= -.6; else b.x = x; if (inside && !home.can(b.x, z)) b.vz *= -.6; else b.z = z;
  if (!inside) { const [a, c] = home.near(b.x, b.z); b.x += (a - b.x) * Math.min(1, dt * 4); b.z += (c - b.z) * Math.min(1, dt * 4); }
  b.turn = Math.atan2(-b.vz, b.vx); b.spin -= v * dt / .22; const f = Math.max(0, 1 - dt * .9); b.vx *= f; b.vz *= f;
}

/* ===== animals of the sea and the rivers. Those with a `wave` live in a tank and never walk: y = 0 is the middle of the body. ===== */
/** Dolphins, whales, manatee, sharks and fish: one body in eight parts, `S` times as big as the drawing (2.6 long). wave: 'up' for a tail that beats up and down, 'side' for one that beats sideways. */
const swimmer = o => species({
  wave: 'up', food: 'fish', cell: .021 * o.S, melt: .06 * o.S, speed: 1.3, turnRate: .8, beat: 1, amp: .2, bank: .5, mouth: 'head', view: 1.4 * o.S, spine: 4, ...o, reach: 1.15 * o.S, top: .26 * o.S * (o.fat || 1), tip: [1.1 * o.S, 0, 0],
  eye: { from: (o.eyeAt || [.72, .02, 0]).map(v => v * o.S), dir: [.25, .12, 1], r: (o.eyeR || .018) * o.S, iris: o.iris },
  build({ addBone, limb: put, both: pair }) {
    const S = o.S, f = o.fat || 1, up = p => p.map(v => v * S), wide = w => ({ k: .035 * S, ...w, ...(w?.k ? { k: w.k * S } : {}) }), limb = (b, p, q, r, t, w) => put(b, up(p), up(q), r * S, t * S, wide(w)), both = (b, p, q, r, t, w) => pair(b, up(p), up(q), r * S, t * S, wide(w)), j = (n, p, at) => addBone(n, p, up(at)), T = [-.2, -.55, -.88, -1.14];
    j('body', null, [0, 0, 0]); j('head', 'body', [.5, 0, 0]); for (let i = 0; i < 4; i++) j('tail' + i, i ? 'tail' + (i - 1) : 'body', [T[i], 0, 0]); j('finL', 'body', [.38, -.1, -.17 * f]); j('finR', 'body', [.38, -.1, .17 * f]);
    limb('body', [.42, 0, 0], [-.15, 0, 0], .235 * f, .24 * f, { k: .03 }); limb('head', [.5, .005, 0], [.74, -.005, 0], .225 * f, (o.blunt || .15) * (o.blunt ? f : 1), { k: .03 });
    limb('tail0', [-.18, 0, 0], [-.55, .01, 0], .235 * f, .165 * f, { k: .03, w: o.slim || 1 }); limb('tail1', [-.55, .01, 0], [-.88, .02, 0], .16 * f, .085 * f, { k: .03, w: o.slim || 1 }); limb('tail2', [-.88, .02, 0], [-1.14, .02, 0], .085 * f, .045 * f, { k: .03, w: o.slim || 1 });
    if (o.beak) { limb('head', [.72, -.05, 0], [.86 + o.beak * .4, -.065, 0], .1, .05, { k: .05 }); limb('head', [.86, -.062, 0], [.86 + o.beak, -.07, 0], .052, .034, { k: .03 }); } if (o.brow) limb('head', [.66, .09, 0], [.72, .07, 0], .13, .11, { k: .05 });
    if (o.snout) limb('head', [.7, -.08, 0], [.86, -.11, 0], .15, .11, { k: .06, w: 1.15 });
    for (const [b, p, q, r, t] of o.fins || []) limb(b, p, q, r, t, { w: .34, tag: 'fin' });
    const [len_, broad, chord] = o.paddle || [.34, .3, .085]; for (const c of [0, .55, 1]) both('fin', [.4 - c * chord * 1.3, -.12, .16 * f], [.4 - len_ * .75 - c * chord * .4, -.12 - len_ * .35, .16 * f + broad], .04, .024, { tag: 'fin', k: .03 });
    if (o.tail === 'fluke') for (const s of [-1, 1]) for (const [x, z] of [[-1.36, .33], [-1.33, .22], [-1.29, .1]]) limb('tail3', [-1.12, .02, 0], [x, .02, z * s], .045, .02, { tag: 'fin', k: .05 });
    if (o.tail === 'round') limb('tail3', [-1.08, .02, 0], [-1.32, .02, 0], .045, .038, { w: 6, tag: 'fin', k: .05 });
    if (o.tail === 'shark') { for (const [x, y] of [[-1.5, .42], [-1.4, .24], [-1.36, -.2], [-1.3, .06]]) limb('tail3', [-1.1, .02, 0], [x, y, 0], .055, .022, { w: .5, tag: 'fin', k: .05 }); }
    if (o.tail === 'fan') for (const y of [-.12, -.05, .05, .12]) limb('tail3', [-1.08, .02, 0], [-1.3, .02 + y, 0], .06, .04, { w: .4, tag: 'fin', k: .05 });
  },
  paint(p, n, tag) { return o.coat(p[0] / o.S, p[1] / o.S, p[2] / o.S, n, tag, noise(p[0] * 7 / o.S, p[1] * 7 / o.S, p[2] * 7 / o.S)); },
});
const mouthLine = (x, y, Z, from, h, bend = .3) => x > from && Math.abs(y - h - Math.max(0, from + .12 - x) * bend) < .009 && Z > .02;
const dolphin = () => swimmer({ name: 'Dolphin', S: 1, tail: 'fluke', beak: .22, brow: true, air: true, jumps: true, speed: 1.9, turnRate: 1.1, fins: [['body', [.02, .18, 0], [-.2, .43, 0], .075, .024], ['body', [-.1, .18, 0], [-.22, .4, 0], .075, .024]],
  coat: (x, y, z, n, tag, q) => { const Z = Math.abs(z); if (mouthLine(x, y, Z, .74, -.068)) return rgb('#3d4a58'); const top = blend(rgb('#54687d'), rgb('#6f859a'), q); return tag === 'fin' ? rgb('#4d6074') : blend(blend(rgb('#94a7b6'), top, smooth(-.02, .13, y)), rgb('#f0ece6'), smooth(-.05, -.15, y)); } });
const orca = () => swimmer({ name: 'Orca', S: 2.25, fat: 1.12, blunt: .13, tail: 'fluke', air: true, jumps: true, speed: 1.8, turnRate: .7, paddle: [.4, .3, .17], eyeAt: [.76, .02, 0], eyeR: .011, cell: .045, fins: [['body', [.06, .2, 0], [-.1, .58, 0], .08, .025], ['body', [-.1, .2, 0], [-.13, .56, 0], .08, .025]],
  coat: (x, y, z, n, tag) => { const black = rgb('#1c2027'), white = rgb('#f7f6f1'), Z = Math.abs(z); if (tag === 'fin') return black; if (Math.hypot((x - .63) / .13, (y - .085) / .05) < 1 && Z > .08) return white; if (x < -.08 && x > -.3 && y > .12 && Z < .2 - (x + .3) * .5) return rgb('#8c949c'); return y < -.1 + (x < -.25 && x > -.62 ? .12 * smooth(-.25, -.4, x) : 0) + (x > .5 ? .03 : 0) && x > -.85 ? white : black; } });
const riverDolphin = () => swimmer({ name: 'River dolphin', S: .9, tail: 'fluke', beak: .36, brow: true, air: true, speed: 1.3, turnRate: 1.2, paddle: [.34, .3, .12], eyeR: .012, fins: [['body', [.1, .18, 0], [-.3, .235, 0], .06, .04]],
  coat: (x, y, z, n, tag, q) => mouthLine(x, y, Math.abs(z), .74, -.07) ? rgb('#8d5a60') : blend(blend(rgb('#e8a3a6'), rgb('#f3bdbb'), q), rgb('#a08c96'), smooth(.02, .2, y) * .55 * (tag === 'fin' ? 1.2 : 1)) });
const manatee = () => swimmer({ name: 'Manatee', S: 1.15, fat: 1.3, tail: 'round', snout: true, air: true, food: 'leaves', speed: .6, turnRate: .5, beat: .6, amp: .13, eyeAt: [.78, .05, 0], eyeR: .011, paddle: [.32, .22, .1],
  bump: (x, y, z) => (noise(x * 9, y * 9, z * 9) - .5) * .02, coat: (x, y, z, n, tag, q) => { const c = blend(rgb('#7f7a75'), rgb('#a29b92'), q); return x > .84 && Math.abs(Math.abs(z) - .04) < .015 && Math.abs(y + .06) < .015 ? rgb('#3a3634') : blend(c, rgb('#d8b9ae'), smooth(-.2, -.3, y) * .6); } });
const reefShark = () => swimmer({ name: 'Reef shark', S: .85, fat: .88, blunt: .11, wave: 'side', tail: 'shark', speed: 1.1, turnRate: 1, amp: .26, paddle: [.38, .3, .11], eyeAt: [.72, .02, 0], eyeR: .014, iris: '#c9c27a', fins: [['body', [.1, .16, 0], [-.12, .42, 0], .075, .024], ['body', [-.04, .16, 0], [-.14, .36, 0], .07, .024], ['tail1', [-.68, .08, 0], [-.78, .19, 0], .04, .022], ['tail1', [-.68, -.06, 0], [-.78, -.16, 0], .04, .022]],
  coat: (x, y, z, n, tag, q) => { if (tag === 'fin' && (y > .33 || y < -.215 || Math.abs(z) > .36 || x < -1.38)) return rgb('#22262b'); if (x > .28 && x < .44 && Math.abs(z) > .12 && y > -.1 && y < .06 && Math.abs(Math.sin(x * 78)) < .28) return rgb('#4a4b4a'); if (y < -.07 && x > .62 && x < .74 && Math.abs(x - .7 + Math.abs(z) * .5) < .01) return rgb('#6d4a48'); return blend(blend(rgb('#8a8577'), rgb('#a39d8c'), q), rgb('#f3f0e6'), smooth(-.01, -.07, y) * (tag === 'fin' ? .3 : 1)); } });
const arapaima = () => swimmer({ name: 'Arapaima', S: .95, fat: .8, blunt: .1, slim: .62, wave: 'side', tail: 'fan', speed: .8, turnRate: .9, amp: .24, paddle: [.16, .07, .06], eyeAt: [.72, .035, 0], eyeR: .013, iris: '#c98a3a', fins: [['tail1', [-.6, .1, 0], [-1, .16, 0], .05, .05], ['tail2', [-.8, .06, 0], [-1.06, .13, 0], .05, .04], ['tail1', [-.6, -.09, 0], [-1, -.13, 0], .05, .05], ['tail2', [-.8, -.05, 0], [-1.06, -.1, 0], .05, .04]],
  coat: (x, y, z, n, tag, q) => { if (x > .56) return mouthLine(x, y, Math.abs(z), .74, .01, 0) ? rgb('#2b3a35') : blend(rgb('#4f6a5c'), rgb('#6d8574'), q); const [a, b] = cells(x * 15, y * 15, z * 15), red = smooth(-.1, -1, x), c = blend(blend(rgb('#6c7f74'), rgb('#8d9c8c'), q), rgb('#d9d3bd'), smooth(-.04, -.16, y) * .8); return b - a < .09 ? blend(shade(c, .72), rgb('#c43a2c'), red) : blend(c, rgb('#b8443a'), red * .55); } });
/** Rays: a flat body whose sides beat like wings. */
const ray = o => species({
  wave: 'wing', food: 'fish', melt: .06, turnRate: .8, beat: .6, bank: .5, mouth: 'head', spine: 3, ...o, tip: [o.L * .5, 0, 0], top: .14,
  build({ addBone, limb, both }) {
    const L = o.L, W = o.W, t = o.thick, k = { k: .05 }; addBone('body', null, [0, 0, 0]); addBone('head', 'body', [L * .3, 0, 0]); addBone('wingL', 'body', [0, 0, -W * .18]); addBone('wingR', 'body', [0, 0, W * .18]); addBone('endL', 'wingL', [0, 0, -W * .33]); addBone('endR', 'wingR', [0, 0, W * .33]);
    for (let i = 0; i < 3; i++) addBone('tail' + i, i ? 'tail' + (i - 1) : 'body', [-L * (.42 + i * .22), 0, 0]);
    limb('body', [L * .3, 0, 0], [-L * .4, 0, 0], t, t * .55, { w: 1.7, k: .08 }); limb('head', [L * .32, 0, 0], [L * .42, 0, 0], t * .8, t * .6, { w: 1.7, k: .06 });
    if (o.round) { for (let i = 0; i <= 16; i++) { const a = -1.56 + i * 3.12 / 16, x = Math.sin(a) * L * .46, z = Math.cos(a) * W * .3; both('wing', [x * .45, 0, W * .08], [x * .8, 0, z], t * .62, t * .3, k); both('end', [x * .8, 0, z], [x, 0, z * 1.62], t * .42, .032, k); } }
    else { for (let i = 0; i < 9; i++) { const c = i / 8, a = mix(L * .3, -L * .34, c), b = mix(L * .1, -L * .3, c), d = mix(-L * .12, -L * .27, c); both('wing', [a, 0, W * .1], [b, 0, W * .33], t * .7, t * .34, k); both('end', [b, 0, W * .33], [d, 0, W * .5], t * .36, .028, k); } both('head', [L * .38, 0, W * .07], [L * .56, -.03, W * .085], .06, .04, { k: .04, tag: 'horn' }); }
    for (let i = 0; i < 3; i++) limb('tail' + i, [-L * (.38 + i * .22), 0, 0], [-L * (.62 + i * .22), 0, 0], [.05, .036, .028][i] * o.rope, [.036, .028, .02][i] * o.rope, { k: .04, tag: 'tail' });
  },
});
const manta = () => ray({ name: 'Manta ray', L: 1.75, W: 3.3, thick: .17, rope: 1, cell: .036, reach: 1.25, speed: 1, eye: { from: [.7, 0, 0], dir: [.15, .1, 1], r: .03 },
  paint([x, y, z], n, tag) { const Z = Math.abs(z), dark = rgb('#22303d'); if (n[1] < -.1) return x > .05 && x < .4 && Z > .08 && Z < .26 && Math.sin(x * 60) > .55 ? rgb('#59646e') : blend(rgb('#f4f4ef'), dark, smooth(1.2, 1.6, Z)); return Math.abs(x - .32 + (Z - .3) * .5) < .1 && Z > .22 && Z < .85 ? rgb('#dfe6e8') : blend(dark, rgb('#32475a'), noise(x * 5, y * 5, z * 5)); } });
const stingray = () => ray({ name: 'River stingray', L: .95, W: .95, thick: .1, rope: .9, round: true, low: true, cell: .021, reach: .5, speed: .6, beat: .9, eye: { from: [.25, .05, 0], dir: [.1, .9, 1], r: .02, iris: '#c98a3a' },
  paint([x, y, z], n, tag) { if (n[1] < -.2) return rgb('#ece4d2'); const [a] = cells(x * 9, 0, z * 9), c = blend(rgb('#6a4d33'), rgb('#83623f'), noise(x * 9, y * 9, z * 9)); return tag !== 'tail' && a < .2 ? rgb('#e8a548') : a < .3 && tag !== 'tail' ? rgb('#35251a') : c; } });
const seaTurtle = () => species({ name: 'Sea turtle', wave: 'row', food: 'leaves', cell: .02, melt: .06, speed: .7, turnRate: .7, beat: .5, bank: .35, air: true, mouth: 'head', spine: 1, reach: .65, top: .2, tip: [.75, 0, 0], eye: { from: [.6, .04, 0], dir: [.3, .15, 1], r: .02 },
  build({ addBone, limb, both }) {
    addBone('body', null, [0, 0, 0]); addBone('head', 'body', [.4, .02, 0]); addBone('finL', 'body', [.28, -.01, -.26]); addBone('finR', 'body', [.28, -.01, .26]); addBone('backL', 'body', [-.36, -.02, -.2]); addBone('backR', 'body', [-.36, -.02, .2]); addBone('tail0', 'body', [-.5, 0, 0]);
    limb('body', [.2, .04, 0], [-.2, .03, 0], .2, .16, { w: 1.75, k: .05, tag: 'shell' }); limb('body', [-.2, .02, 0], [-.44, 0, 0], .14, .06, { w: 1.6, k: .06, tag: 'shell' }); limb('body', [.25, -.05, 0], [-.3, -.05, 0], .15, .1, { w: 1.9, k: .03, tag: 'plate' });
    limb('head', [.36, .02, 0], [.56, .03, 0], .09, .085, { k: .04 }); limb('head', [.58, .035, 0], [.67, .02, 0], .088, .05, { k: .04 }); limb('tail0', [-.48, 0, 0], [-.58, -.01, 0], .04, .022);
    for (const c of [0, 1]) { both('fin', [.32 - c * .1, -.02, .24], [.24 - c * .1, -.03, .56], .055, .045, { k: .04, tag: 'flip' }); both('fin', [.24 - c * .1, -.03, .56], [.0 - c * .02, -.04, .86], .045, .022, { k: .04, tag: 'flip' }); both('back', [-.34 - c * .06, -.02, .2], [-.56 - c * .05, -.03, .4 - c * .1], .05, .028, { k: .04, tag: 'flip' }); }
  },
  paint([x, y, z], n, tag) { const [a, b] = cells(x * 5.5, 0, z * 5.5); if (tag === 'shell' && n[1] > -.1) return b - a < .07 ? rgb('#d9c48a') : blend(rgb('#6d5a2c'), rgb('#4b6238'), smooth(.1, .5, a)); if (tag === 'plate' || tag === 'shell') return rgb('#ead9a0'); const [c, d] = cells(x * 14, y * 14, z * 14); return n[1] < -.4 ? rgb('#e6dcb8') : d - c < .13 ? rgb('#e3d8ae') : rgb('#5b6b44'); } });
/** On land and in a tank. */
const seal = o => species({
  style: 'quad', dives: true, food: 'fish', foodSize: 1.6, swim: 1.2, float: .42, swimNeck: [-.75, -.1, .7], cell: .022, melt: .09, speed: .5, stride: .3, duty: .66, lift: .06, flex: .5, crouch: .02, turnRate: 1.1, reach: .62, bob: .03, roll: .05, lie: .13, dip: .04, bend: [.7, 0, .2], rest: [.8, 0, -.5], sway: .08, tails: 1, tailRest: [0], tailSwing: 0,
  eye: { from: [.66, 1.03, 0], dir: [.4, .15, 1], r: .021 }, nose: { at: [.885, 1, 0], r: .024, col: '#17120f' }, mouth: 'head', tip: [.9, .97, 0],
  build({ addBone, limb, both, leg }) {
    addBone('body', null, [0, .4, 0]); addBone('hips', 'body', [-.25, .34, 0]); addBone('chest', 'body', [.12, .45, 0]); addBone('neck', 'chest', [.32, .6, 0]); addBone('head', 'neck', [.52, .94, 0]); addBone('tail0', 'hips', [-.8, .2, 0]); addBone('earL', 'head', [.56, 1.03, -.07]); addBone('earR', 'head', [.56, 1.03, .07]);
    leg('hind', 'hips', 0, [-.72, .2, .07], [-.82, .16, .13], [-.95, .06, .16], [-.78, 0, .2]); leg('front', 'chest', .75, [.28, .42, .15], [.2, .26, .26], [.28, .06, .3], [.42, 0, .38]);
    limb('hips', [-.7, .2, 0], [-.3, .32, 0], .12, .23); limb('body', [-.32, .33, 0], [.08, .43, 0], .235, .265); limb('chest', [.08, .44, 0], [.3, .58, 0], .265, .2); limb('neck', [.3, .58, 0], [.5, .9, 0], .19, .115); limb('head', [.52, .97, 0], [.66, 1.01, 0], .11, .1, { k: .05 }); limb('head', [.7, .995, 0], [.84, .98, 0], .072, .05, { k: .05, tag: 'snout' }); limb('tail0', [-.8, .2, 0], [-.9, .17, 0], .04, .025);
    if (o.walrus) { limb('hips', [-.62, .24, 0], [-.3, .36, 0], .17, .29); limb('body', [-.32, .36, 0], [.1, .44, 0], .3, .32); limb('chest', [.08, .46, 0], [.3, .62, 0], .32, .25); limb('neck', [.3, .6, 0], [.5, .9, 0], .24, .15); limb('head', [.68, .96, 0], [.78, .94, 0], .12, .11, { w: 1.3, k: .05, tag: 'snout' }); for (const z of [-1, 1]) limb('head', [.79, .9, z * .06], [.88, .56, z * .075], .03, .016, { k: .015, tag: 'tusk' }); }
    else both('ear', [.555, 1.045, .1], [.52, 1.03, .13], .02, .014, { k: .015 });
    for (const s of ['L', 'R']) { const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], K = { k: .05, tag: 'flip' }; limb('hindU' + s, p(-.7, .2, .06), p(-.82, .16, .13), .085, .06, K); limb('hindD' + s, p(-.82, .16, .13), p(-.95, .06, .16), .06, .045, K); for (const q of [-.05, .03]) limb('hindF' + s, p(-.95, .05, .16), p(-.72, .024, .22 + q), .045, .024, K);
      limb('frontU' + s, p(.27, .42, .14), p(.2, .26, .26), .11, .075, K); limb('frontD' + s, p(.2, .26, .26), p(.28, .06, .3), .075, .055, K); for (const q of [-.06, .05]) limb('frontF' + s, p(.26, .05, .3), p(.47, .026, .4 + q), .055, .026, K); }
  },
  paint([x, y, z], n, tag) { if (tag === 'flip' && y < .2) return rgb('#2e221b'); const c = blend(rgb('#5a3f2c'), rgb('#7d5b40'), noise(x * 8, y * 8, z * 8)); if (tag === 'snout') return x > .7 && Math.abs(y - .965) < .007 ? rgb('#231913') : blend(c, rgb('#9a7a5a'), .4); return blend(c, rgb('#a5835f'), smooth(-.1, -.9, n[1]) * .4); }, ...o,
});
const seaLion = () => seal({ name: 'Sea lion' });
const walrus = () => seal({
  name: 'Walrus', walrus: true, size: 1.65, speed: .32, stride: .28, turnRate: .5, swim: .65, lie: .06, food: 'fish', cell: .021, eye: { from: [.62, 1.03, 0], dir: [.45, .25, 1], r: .014 }, nose: { at: [.905, .985, 0], r: [.012, .02, .035], col: '#2a1a16' }, tip: [.9, .9, 0], bump: (x, y, z) => (noise(x * 11, y * 11, z * 11) - .5) * .02 * smooth(.6, .5, x),
  paint([x, y, z], n, tag) { if (tag === 'tusk') return rgb('#f3ead2'); if (tag === 'flip' && y < .2) return rgb('#5c3b30'); const c = blend(rgb('#8a5a48'), rgb('#b0826a'), noise(x * 9, y * 9, z * 9)); if (tag === 'snout') return x > .8 && cells(x * 42, y * 42, z * 42)[0] < .22 ? rgb('#6a4538') : blend(c, rgb('#d9b99a'), .65); return blend(c, rgb('#c99a80'), smooth(-.1, -.9, n[1]) * .5); },
});
const giantOtter = () => species({
  name: 'Giant otter', style: 'quad', dives: true, food: 'fish', foodSize: 1.2, swim: 1.2, float: .24, swimNeck: [.1, 0, .05], cell: .0165, melt: .06, speed: .7, stride: .5, duty: .6, lift: .06, flex: .7, crouch: .015, turnRate: 1.5, reach: .5, bob: .012, roll: .04, lie: .15, dip: .05, bend: [.7, 0, .2], rest: [.5, 0, -.3], sway: .14, tails: 4, tailRest: [-.1, 0, .05, .05],
  eye: { from: [.66, .455, 0], dir: [.5, .3, 1], r: .014 }, nose: { at: [.835, .42, 0], r: .02, col: '#2a1a14' }, mouth: 'head', tip: [.84, .38, 0],
  build({ addBone, limb, both, leg }) {
    addBone('body', null, [0, .3, 0]); addBone('hips', 'body', [-.15, .3, 0]); addBone('chest', 'body', [.1, .3, 0]); addBone('neck', 'chest', [.38, .33, 0]); addBone('head', 'neck', [.56, .41, 0]); const T = [[-.46, .3], [-.68, .2], [-.88, .12], [-1.06, .08], [-1.24, .06]].map(p => [...p, 0]); for (let i = 0; i < 4; i++) addBone('tail' + i, i ? 'tail' + (i - 1) : 'hips', T[i]); addBone('earL', 'head', [.6, .49, -.07]); addBone('earR', 'head', [.6, .49, .07]);
    leg('hind', 'hips', 0, [-.36, .27, .09], [-.26, .17, .12], [-.4, .06, .12], [-.33, 0, .12]); leg('front', 'chest', .75, [.3, .26, .09], [.23, .16, .11], [.28, .05, .11], [.35, 0, .11]);
    limb('hips', [-.4, .29, 0], [-.12, .31, 0], .12, .14); limb('body', [-.14, .31, 0], [.12, .3, 0], .14, .135); limb('chest', [.1, .3, 0], [.36, .33, 0], .135, .115); limb('neck', [.36, .33, 0], [.56, .41, 0], .11, .095); limb('head', [.58, .435, 0], [.68, .43, 0], .09, .08, { w: 1.1, k: .04 }); limb('head', [.72, .41, 0], [.79, .4, 0], .058, .046, { w: 1.3, k: .04, tag: 'snout' }); both('ear', [.6, .5, .075], [.6, .51, .09], .024, .02, { k: .015 });
    for (let i = 0; i < 4; i++) limb('tail' + i, T[i], T[i + 1], [.085, .06, .045, .034][i], [.06, .045, .034, .02][i], { w: [1.1, 1.4, 1.8, 2][i], k: .04 });
    for (const s of ['L', 'R']) { const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], K = { k: .035, tag: 'leg' }; for (const [n, H, N, A, F, r] of [['hind', [-.36, .27, .08], [-.26, .17, .12], [-.4, .06, .12], [-.33, 0, .12], .085], ['front', [.3, .26, .08], [.23, .16, .11], [.28, .05, .11], [.35, 0, .11], .065]]) { limb(n + 'U' + s, p(...H), p(...N), r, r * .65, K); limb(n + 'D' + s, p(...N), p(...A), r * .65, .034, K); for (const q of [-.025, .025]) limb(n + 'F' + s, p(A[0], .03, A[2]), p(F[0] + .05, .02, F[2] + q), .032, .02, { k: .02, tag: 'foot' }); } }
  },
  paint([x, y, z], n, tag) { const c = blend(rgb('#4a2f20'), rgb('#6b4630'), noise(x * 14, y * 14, z * 14)); if (tag === 'foot') return rgb('#33211a'); return x > .4 && y < .385 && n[1] < .1 && noise(x * 12, y * 12, z * 12 + 5) > .34 ? rgb('#efdcae') : tag === 'snout' && y < .4 ? rgb('#dcc59a') : c; },
});

const camel = () => horse({
  name: 'Camel', zoom: 78, size: 1.22, plain: true, hump: true, slim: .86, neck: [[.95, 1.2, 0], .3, .2], eatY: .2, speed: .95, stride: 1.2, eye: { from: [1.3, 1.79, 0], dir: [.3, .3, 1], r: .026 }, tip: [1.6, 1.49, 0], bend: [.35, .35, .1], rest: [.2, .15, .05], bump: (x, y, z) => (noise(x * 14, y * 9, z * 14) - .5) * .02,
  paint([x, y, z], n, tag) { const c = blend(rgb('#b9854c'), rgb('#d9ab70'), noise(x * 8, y * 8, z * 8)), dark = rgb('#8a5c33'); if (tag === 'hoof') return rgb('#8d7257'); if (tag === 'tuft' || tag === 'hump' && y > 1.62) return dark; if (x > 1.45 && Math.abs(y - 1.55 + (x - 1.55) * .5) < .009) return rgb('#4a3322'); return x > 1.5 ? blend(c, rgb('#ecd2a6'), .5) : blend(c, rgb('#ecd2a6'), smooth(-.3, -.9, n[1]) * .5); },
});
const oryx = () => horse({
  name: 'Oryx', zoom: 100, size: .84, plain: true, straight: true, stride: 1.05,
  paint([x, y, z], n, tag) { const white = blend(rgb('#e9e2d4'), rgb('#fbf8f0'), noise(x * 7, y * 7, z * 7)), dark = rgb('#4a2f22'); if (tag === 'horn') return Math.sin(y * 90) > .3 && y < 2.1 ? rgb('#4b423b') : rgb('#2a2522'); if (tag === 'hoof' || tag === 'tuft') return rgb('#1f1a18'); if (x > .92 && y > 1.3) return x < 1.12 && Math.abs(z) < .05 && n[1] > .2 || x > 1.08 && x < 1.2 || Math.abs(x - 1 - (1.62 - y) * .3) < .035 && Math.abs(z) > .06 ? dark : white; if (tag === 'leg' && y < .85) return y > .3 || n[0] > .4 ? blend(dark, rgb('#7d5138'), noise(x * 9, y * 9, z * 9)) : white; return x > .55 && y < 1.32 && n[0] > .3 ? blend(white, rgb('#8a5a3c'), .75) : white; },
});
/** Both hind legs push off together; the feet still stand still until they leave the ground. */
const kangaroo = () => species({
  name: 'Kangaroo', style: 'quad', zoom: 120, food: 'hay', foodSize: .5, cell: .019, melt: .08, speed: 1.35, stride: 1.25, duty: .42, lift: .16, flex: 1, crouch: .05, turnRate: 1.6, reach: .55, bob: 0, roll: 0, lie: .3, hops: .24, bow: [.5, 1.02], bend: [.5, 0, .1], rest: [.5, 0, -.2], tails: 4, tailRest: [-.1, .05, 0, 0],
  eye: { from: [.31, 1.44, 0], dir: [.45, .25, 1], r: .02 }, nose: { at: [.52, 1.37, 0], r: .02, col: '#1f1815' }, mouth: 'head', tip: [.53, 1.33, 0],
  build({ addBone, limb, both, leg }) {
    addBone('body', null, [-.08, .66, 0]); addBone('hips', 'body', [-.08, .64, 0]); addBone('chest', 'body', [.08, .92, 0]); addBone('neck', 'chest', [.2, 1.16, 0]); addBone('head', 'neck', [.28, 1.37, 0]); for (const [s, z] of [['L', -1], ['R', 1]]) { addBone('ear' + s, 'head', [.26, 1.48, z * .05]); addBone('arm' + s, 'chest', [.2, 1.04, z * .11]); }
    const T = [[-.26, .52], [-.5, .27], [-.74, .12], [-.98, .06], [-1.2, .045]].map(p => [...p, 0]); for (let i = 0; i < 4; i++) addBone('tail' + i, i ? 'tail' + (i - 1) : 'hips', T[i]);
    leg('hind', 'hips', 0, [-.1, .6, .12], [.14, .42, .16], [-.22, .13, .14], [.04, 0, .14]);
    limb('hips', [-.14, .56, 0], [-.04, .72, 0], .2, .2); limb('body', [-.05, .7, 0], [.06, .9, 0], .19, .165); limb('chest', [.06, .9, 0], [.17, 1.12, 0], .16, .11); limb('neck', [.17, 1.1, 0], [.28, 1.38, 0], .1, .07); limb('head', [.28, 1.41, 0], [.36, 1.4, 0], .088, .075, { k: .04 }); limb('head', [.38, 1.385, 0], [.49, 1.35, 0], .058, .038, { k: .04, tag: 'snout' });
    both('ear', [.25, 1.47, .045], [.2, 1.66, .08], .03, .026, { w: .8, k: .015, tag: 'ear' }); both('arm', [.2, 1.02, .1], [.3, .86, .12], .04, .028, { k: .03, tag: 'arm' }); both('arm', [.3, .86, .12], [.43, .82, .1], .028, .024, { k: .02, tag: 'paw' });
    for (let i = 0; i < 4; i++) limb('tail' + i, T[i], T[i + 1], [.12, .085, .06, .048][i], [.085, .06, .048, .03][i], { k: .06, tag: 'tail' });
    for (const s of ['L', 'R']) { const z = s === 'L' ? -1 : 1, p = (x, y, q) => [x, y, q * z], K = { k: .05, tag: 'leg' }; limb('hindU' + s, p(-.1, .6, .1), p(.13, .43, .15), .17, .085, K); limb('hindD' + s, p(.14, .42, .16), p(-.22, .14, .14), .075, .036, K); limb('hindF' + s, p(-.22, .06, .14), p(.12, .032, .145), .04, .03, { k: .02, tag: 'paw' }); }
  },
  paint([x, y, z], n, tag) { const c = blend(rgb('#9c6238'), rgb('#c48a56'), noise(x * 16, y * 10, z * 16)), pale = rgb('#ecd9bd'); if (tag === 'paw') return blend(c, rgb('#3b2820'), .7); if (tag === 'ear') return n[0] > .3 ? rgb('#e3b9a0') : c; if (tag === 'tail') return x < -1 ? blend(c, rgb('#3b2820'), .6) : c; if (tag === 'snout') return y < 1.36 ? pale : blend(c, rgb('#6d4630'), .4); return blend(c, pale, n[0] > .1 && tag !== 'leg' ? smooth(.15, .7, n[0] - n[1] * .3) * .9 : 0); },
});
const cassowary = () => wader({
  name: 'Cassowary', zoom: 115, cell: .018, melt: .06, speed: .8, stride: .85, lift: .13, crouch: .04, turnRate: 1.2, reach: .5, bob: .02, roll: .015, food: 'leaves', foodSize: .4, lie: .72, dip: .3, eatY: .1, bend: [1, .3, -.25], rest: [.2, .1, .1],
  shape: { hip: [0, .92, .14], body: [-.05, 1.06, .3], neck: [.34, 1.2], neck1: [.46, 1.42], head: [.5, 1.62] }, thin: [.05, .065], leg: .04, thigh: 2.9, eye: { from: [.545, 1.665, 0], dir: [.3, .2, 1], r: .014, iris: '#c8642a' }, tip: [.735, 1.6, 0], bump: (x, y, z) => (y > .7 && y < 1.4 && x < .36 ? (noise(x * 18, y * 9, z * 18) - .5) * .07 : 0),
  bill(limb, [x, y]) { limb('head', [x + .09, y + .025, 0], [x + .22, y - .015, 0], .035, .014, { k: .02, tag: 'bill' }); limb('head', [x + .02, y + .08, 0], [x - .02, y + .2, 0], .05, .022, { w: .45, k: .02, tag: 'casque' }); for (const z of [-1, 1]) limb('neck1', [x - .0, y - .16, z * .02], [x + .03, y - .3, z * .025], .022, .026, { k: .01, tag: 'wattle' }); },
  paint([x, y, z], n, tag) { if (tag === 'bill') return rgb('#2d2a2a'); if (tag === 'casque') return blend(rgb('#8a7a5a'), rgb('#5c5140'), smooth(1.68, 1.82, y)); if (tag === 'wattle') return rgb('#d23a34'); if (tag === 'leg' || tag === 'thigh' && y < .6) return blend(rgb('#7d7a6d'), rgb('#a39e8c'), noise(x * 14, y * 14, z * 14)); if (x > .36 && y > 1.36) return y > 1.6 ? rgb('#5fb0d8') : x < .44 ? rgb('#e06a3a') : rgb('#2b67b8'); return blend(rgb('#141317'), rgb('#35323a'), noise(x * 20, y * 8, z * 20)); },
});
const capybara = () => heavy({
  name: 'Capybara', capy: true, zoom: 160, size: .62, food: 'hay', foodSize: .7, swim: .6, float: .66, swimNeck: [.1, 0, .12], tip: [1.21, .7, 0], eye: { from: [.86, .95, 0], dir: [.25, .35, 1], r: .02 }, nose: { at: [1.2, .86, 0], r: [.02, .02, .05], col: '#2a1d17' }, bend: [.55, 0, .25], bump: (x, y, z) => (noise(x * 26, y * 14, z * 26) - .5) * .022,
  paint([x, y, z], n, tag) { if (tag === 'leg' && y < .1) return rgb('#3a2b22'); const c = blend(rgb('#8a5c34'), rgb('#b98650'), noise(x * 18, y * 9, z * 18)); return x > 1.12 && Math.abs(y - .73) < .012 ? rgb('#3a261b') : tag === 'muzzle' ? blend(c, rgb('#5f4129'), .45) : blend(c, rgb('#cfa26a'), smooth(-.2, -.9, n[1]) * .5); },
});
const anteater = () => heavy({
  name: 'Giant anteater', ant: true, zoom: 120, size: .84, food: 'leaves', foodSize: .3, speed: .6, tip: [1.42, .5, 0], reach: .7, eye: { from: [.86, .78, 0], dir: [.3, .3, 1], r: .013 }, nose: { at: [1.41, .53, 0], r: .022, col: '#1c1715' }, bend: [.35, 0, .1], rest: [.15, 0, -.1], bump: (x, y, z) => (noise(x * 12, y * 22, z * 22) - .5) * (x < -.8 ? .1 : .03) * smooth(.1, .3, y) * smooth(.95, .7, x),
  paint([x, y, z], n, tag) { const f = noise(x * 10, y * 24, z * 24), c = blend(rgb('#5d5249'), rgb('#9a8d7f'), f), dark = blend(rgb('#1f1b1a'), rgb('#3a322e'), f), pale = rgb('#efe9dd'); if (tag === 'tail') return blend(rgb('#4a3d34'), rgb('#7d6b5b'), f); if (tag === 'leg' && x > 0) return y < .1 ? dark : y > .16 && y < .24 ? dark : pale; if (tag === 'leg' && y < .4) return dark; if (x > .7) return blend(c, rgb('#8a7a69'), .5); const s = y - .68 + (x - .1) * -.42 + .02, w = Math.abs(s - .05); return x > -.3 && w < .1 * smooth(-.3, .35, x) + .015 ? dark : x > -.3 && w < .1 * smooth(-.3, .35, x) + .05 ? pale : c; },
});
const lynx = () => cat({
  name: 'Lynx', stub: true, size: .8, slim: .92, zoom: 150, bushy: 1.4, stride: .84, cell: .022, nose: { at: [1.052, .853, 0], r: [.02, .018, .028], col: '#9a5a50' }, bump: (x, y, z) => (noise(x * 24, y * 12, z * 24) - .5) * .018 * smooth(.2, .45, y),
  more(limb) { for (const s of [-1, 1]) { limb('head', [.755, 1.03, .1 * s], [.745, 1.12, .115 * s], .045, .016, { k: .02, tag: 'earcap' }); limb('head', [.745, 1.11, .115 * s], [.74, 1.2, .12 * s], .013, .008, { k: .01, tag: 'tip' }); limb('head', [.82, .8, .1 * s], [.8, .68, .13 * s], .06, .025, { k: .04, tag: 'ruff' }); } },
  paint(p, n, tag) { const [x, y] = p; if (tag === 'tip' || tag === 'tail' && x < -.86) return rgb('#1b1613'); if (tag === 'ruff') return y < .72 ? rgb('#2d2520') : rgb('#efe6d6'); return LYNX(p, n, tag); },
});
const LYNX = spotted('#c79a68', '#a87d50', '#f3ecdf', (x, y, z) => cells(x * 15, y * 15, z * 15)[0] < .22 ? rgb('#5a3f2a') : null);

/* ===== moving: feet are planted in the world, legs are solved from them ===== */
class Animal {
  /** pen: a Home, see game.js. mates: everybody in the pen; this one may be among them. */
  constructor(kind, pen, mates = [], s = 1) { // s: how much of its full size it has; a young one keeps to `mum`
    Object.assign(this, { s, mum: null, k: kind, pen, mates, play: 0, grip: 0, perch: 0, rise: 0, fore: 0, climb: null, toy: null, path: [], yaw: rnd(2 * PI), v: 0, w: 0, phase: 0, t: rnd(9), now: 'walk', left: 6, walk: 0, eat: 0, sleep: 0, food: null, goal: null, bend: 0, swimT: 0, base: 0, dive: 0, tipped: 0, deep: 0, afloat: 0, blink: 2, look: 0, lookTo: 0 });
    for (let i = 0; i < 20; i++) { [this.x, this.z] = pen.spot(); if (!this.crowded([this.x, this.z])) break; }
    this.feet = kind.legs.map(l => ({ p: this.out(l.toe[0], l.toe[2]), y: 0, sw: false }));
    this.go(this.roam()); this.m = kind.bones.map(() => ONE); if (!kind.sit) this.solveReach(); this.pose();
  }
  out(x, z) { const c = Math.cos(this.yaw), s = Math.sin(this.yaw); return [this.x + (c * x + s * z) * this.s, this.z + (c * z - s * x) * this.s]; }
  into(p) { const c = Math.cos(this.yaw), s = Math.sin(this.yaw), x = p[0] - this.x, z = p[1] - this.z; return [(c * x - s * z) / this.s, (s * x + c * z) / this.s]; }
  get reach() { return this.k.reach * this.s; }
  go(goal) { this.goal = goal; this.path = this.pen.way([this.x, this.z], goal); }
  /** Out of the pen: walk through these places too, and wait at the last one. */
  stray(points) {
    if (!this.pen.street) { const home = this.pen; this.start('idle'); this.now = 'walk'; this.path = home.way([this.x, this.z], points[0]); this.pen = { street: true, box: [-1e3, -1e3, 1e3, 1e3], route: (a, b) => [b], way: (a, b) => [b], height: (x, z) => home.height(x, z), depth: (x, z) => home.depth(x, z), can: () => true, toys: [], deep: [] }; points = points.slice(1); }
    this.path.push(...points); this.goal = this.path.at(-1);
  }
  /** On the way home and there. */
  get back() { return this.path.length < 2 && Math.hypot(this.goal[0] - this.x, this.goal[1] - this.z) < this.reach * .5; }
  crowded(g) { return this.mates.some(o => o !== this && Math.hypot(o.x - g[0], o.z - g[1]) < (this.reach + o.reach) * .9); }
  roam() { for (let i = 0, g; ; i++) { g = this.pen.spot(); if (this.mum && i < 15 && Math.hypot(g[0] - this.mum.x, g[1] - this.mum.z) > (this.reach + this.mum.reach) * 1.6) continue; if (i > 20 || Math.hypot(g[0] - this.x, g[1] - this.z) > this.reach * 2 && !this.crowded(g)) return g; } }
  lane() { const l = this.pen.deep; let g; for (let i = 0; i < 12; i++) { g = l[Math.random() * l.length | 0]; if (!this.crowded(g)) break; } return g; }
  /** Where to stand still: here, or somewhere else when a friend is already in this place. */
  rest() { const g = this.pen.near(this.x, this.z); return this.mates.some(o => o !== this && Math.hypot(o.x - g[0], o.z - g[1]) < (this.reach + o.reach) * .55) ? this.roam() : g; }
  reachBall(b) { return this.pen.can(b.x, b.z) ? [b.x, b.z] : this.pen.near(b.x, b.z); }
  /** Water depth at a spot; 0 on land. */
  water(x, z) { return this.k.float ? this.k.float * 1.3 * this.pen.depth(x, z) : 0; }
  get canSwim() { return !!(this.k.float && this.pen.canSwim); }
  start(now) {
    this.now = now; this.there = false; this.left = now === 'walk' ? 99 : now === 'swim' ? 22 : now === 'sleep' ? 11 : now === 'eat' ? 10 : now === 'play' ? 14 : 4 + Math.random() * 3; Object.assign(this, { trip: 0, toy: null, climb: null, grip: 0, perch: 0, rise: 0, fore: 0 });
    if (now !== 'play') return this.go(now === 'walk' ? this.roam() : now === 'swim' ? this.lane() : this.rest()); // eating, resting and looking happen on the shore
    const l = this.pen.toys, t = this.toy = l[Math.random() * l.length | 0]; if (!t) return this.start('idle'); const [x, z] = centre(t);
    if (t.type === 'ball') { const b = ballOf(t); return this.go(this.reachBall(b)); }
    if (t.type === 'frame' && this.k.climb && this.s === 1) { const s = this.x < x ? -1 : 1, near = this.pen.near(x + s * (1.3 + this.k.reach), z), foot = [x + s * (.72 + this.k.reach * .62), z]; if (Math.abs(near[1] - z) < 1.2 && (near[0] - x) * s > .9 && !this.mates.some(o => o !== this && o.toy === t)) { this.go(near); this.path.push(foot); this.goal = foot; this.climb = -1; return; } }
    const p = this.pen.beside(t, Math.max(.3, this.k.tip[0] * .92 * this.s)); if (!p) return this.start('idle'); this.go(p[0]); this.path.push(p[1]); this.goal = p[1];
  }
  step(dt) {
    const k = this.k; this.t += dt; this.left -= dt;
    let v = 0, w = 0;
    const ball = this.now === 'play' && this.toy.type === 'ball' && ballOf(this.toy); if (ball && (this.chase = (this.chase || 0) - dt) < 0) { this.chase = .5; this.go(this.reachBall(ball)); }
    while (this.path.length > 1 && Math.hypot(this.path[0][0] - this.x, this.path[0][1] - this.z) < Math.min(.5, this.reach * .5)) this.path.shift();
    const last = this.path.length < 2, [ax_, az_] = this.path[0] || this.goal, gx = ax_ - this.x, gz = az_ - this.z, far = Math.hypot(gx, gz), roams = this.now === 'walk' || this.now === 'swim' || !!ball, ashore = roams || (this.there ||= last && far < this.reach * (this.climb ? .15 : .3)); // once there it stays, even if it drifts on a little
    if ((roams || !ashore) && this.sleep < .15 && this.eat < .15) {
      let dx = gx, dz = gz, slow = 1; const P = this.pen, narrow = P.pool && !P.can(this.x, this.z) && !P.pool.can(this.x, this.z), near = roams && !ball && !P.street && !narrow ? this.mates.map(o => [o, Math.hypot(this.x - o.x, this.z - o.z), (this.reach + o.reach) * 1.15]).filter(([o, d, r]) => o !== this && d < r) : [];
      if (near.length) { // steer around the others, but never towards the fence
        dx /= far || 1; dz /= far || 1; for (const [o, d, r] of near) { const p = 2.2 * (1 - d / r), ax = (this.x - o.x) / (d || 1), az = (this.z - o.z) / (d || 1); dx += ax * p; dz += az * p; if (ax * Math.cos(this.yaw) - az * Math.sin(this.yaw) < -.4) slow = Math.min(slow, mix(.2, 1, d / r)); }
        if (!this.pen.can(this.x + dx * this.reach * 1.5, this.z + dz * this.reach * 1.5)) { dx = gx; dz = gz; } if (Math.random() < dt * .4) this.go(this.now === 'swim' ? this.lane() : this.roam());
      }
      const a = wrap(Math.atan2(-dz, dx) - this.yaw), street = this.pen.street; if (street) this.left = 99;
      if (roams && !ball && !street && last && far < this.reach * .35) this.now === 'swim' ? this.go(this.lane()) : near.length && Math.random() < .8 ? this.go(this.roam()) : this.left = 0;
      w = clamp(a * 1.6, -k.turnRate, k.turnRate); v = mix(k.speed, k.swim || 0, this.afloat) * smooth(1.1, .15, Math.abs(a)) * slow; if (street && this.back) v = w = 0;
      if (Math.abs(a) > .15 && !this.pen.can(this.x + Math.cos(this.yaw) * .5, this.z - Math.sin(this.yaw) * .5)) v = 0; // something right in front: turn first
    }
    let facing = false; if (this.now === 'play' && !ball && ashore) { const [x, z] = centre(this.toy), a = wrap(Math.atan2(this.z - z, x - this.x) - this.yaw); w = clamp(a * 2, -k.turnRate, k.turnRate); facing = Math.abs(a) < .12; if (facing) this.toy.busy = 1; }
    if (ball) { const n = this.out(k.tip[0], 0), d = Math.hypot(ball.x - n[0], ball.z - n[1]); if (d < .3 + k.reach * .25) { const a = Math.atan2(ball.z - this.z, ball.x - this.x) + (Math.random() - .5) * .8, u = 1.6 + k.reach * 1.4; ball.vx = Math.cos(a) * u; ball.vz = Math.sin(a) * u; } }
    if (this.climb !== null) this.climbing(dt, facing);
    if (!ashore || this.climb >= 0 && this.climb !== null) this.left += dt;
    if (this.left <= 0) { const toy = this.pen.toys.length ? 'play' : 'idle', swim = this.canSwim ? 'swim' : 'eat'; this.start(this.now === 'walk' ? ['idle', 'eat', toy, toy, swim, this.canSwim ? 'swim' : 'idle', 'sleep'][Math.random() * 7 | 0] : 'walk'); }
    this.v += clamp(v - this.v, -k.speed * dt * 1.8, k.speed * dt * 1.4); this.w += clamp(w - this.w, -k.turnRate * dt * 3, k.turnRate * dt * 3);
    this.deep = this.water(this.x, this.z); { // up and down in a tank
      const at = this.pen.pool && this.pen.zone(this.x, this.z); if (at === 'ramp') { const { foot, dir } = this.pen.ramp, side = ((this.z - foot[1]) * dir[0] - (this.x - foot[0]) * dir[1]) * Math.min(1, dt * 3); this.x += side * dir[1]; this.z -= side * dir[0]; } // keep to the middle of the ramp
      if (this.now === 'swim' && at && at !== 'tank' && (this.trip += dt) < 60) this.left = 40; // the way there does not count
      const h = this.pen.height(this.x, this.z), up = this.up = this.up === undefined ? h : this.up + clamp(h - this.up, -3 * dt, 3 * dt), can = this.pen.pool && this.afloat > .95 && this.now === 'swim' && this.pen.pool.can(this.x, this.z), want = can && Math.sin(this.t * .7 + this.reach * 9) > -.2 ? 1.5 : 0, v = clamp((want - this.dive) * 1.2, -.9, .9); this.dive = Math.max(0, this.dive + v * dt); this.tipped += (clamp(-v * .5, -.5, .5) * (this.dive > .02 ? 1 : 0) - this.tipped) * Math.min(1, dt * 4); this.base = up - this.dive; this.wet = at === 'tank' && up > this.pen.level - .02; }
    this.afloat = k.float ? smooth(.55, .95, this.deep / k.float) : 0; this.swimT += dt * (.35 + .65 * Math.min(1, this.v / (k.swim || 1)));
    const go = dt * (1 - .9 * smooth(.06, .11, Math.max(...this.feet.map(f => f.stretch || 0)) / k.reach)); // the body waits for a leg that is at full reach
    this.yaw += this.w * go; const c = Math.cos(this.yaw), s = Math.sin(this.yaw); const [x0, z0, x1, z1] = this.pen.box, rim = Math.min(.3, k.reach * .5); this.x = clamp(this.x + c * this.v * this.s * go, x0 + rim, x1 - rim); this.z = clamp(this.z - s * this.v * this.s * go, z0 + rim, z1 - rim); // whatever happens, nobody leaves the pen

    const moving = this.v > .02 * k.speed || Math.abs(this.w) > .03;
    const away = (l, f) => { const h = this.into(f.p); return Math.hypot(h[0] - l.toe[0], h[1] - l.toe[2]) > k.reach * .03; };
    const busy = moving || this.feet.some((f, i) => f.sw || away(k.legs[i], f)), rate = busy ? Math.max(this.v / k.stride + Math.abs(this.w) * k.reach * 2.3 / k.stride, .35 * k.speed / k.stride) : 0;
    this.phase = busy ? (this.phase + rate * dt) % 1 : k.duty; // from a stand, the first leg lifts at once
    const per = rate ? this.v / rate : 0;
    k.legs.forEach((l, i) => {
      const f = this.feet[i], ph = (this.phase + l.off) % 1, u = (ph - k.duty) / (1 - k.duty);
      if (u < 0) { if (f.sw) { f.sw = false; f.y = 0; f.p = f.land; } return; }
      if (!f.sw) { if (u > .97 || !(moving || away(l, f))) return; f.sw = true; f.from = f.p; f.u0 = u; }
      const q = (u - f.u0) / (1 - f.u0), e = smooth(0, 1, q), ahead = (1 - u) * (1 - k.duty) + k.duty / 2; // cycles until this foot is halfway through its next stand
      const a = this.w / rate * ahead, h = this.out(l.toe[0] * Math.cos(a) + l.toe[2] * Math.sin(a) + ahead * per, l.toe[2] * Math.cos(a) - l.toe[0] * Math.sin(a));
      f.land = h; f.p = [mix(f.from[0], h[0], e), mix(f.from[1], h[1], e)]; f.y = k.lift * Math.sin(PI * q) * (.45 + .55 * Math.min(1, this.v / k.speed)); f.q = q;
    });

    const ease = (n, to, s) => this[n] += (to - this[n]) * Math.min(1, dt * s), still = !busy && ashore;
    ease('walk', Math.min(1, this.v / k.speed) * (1 - this.afloat), 5); ease('eat', this.now === 'eat' && still ? 1 : 0, 2.6); ease('play', facing && this.climb === null ? 1 : 0, 3); ease('sleep', this.now === 'sleep' && still ? 1 : 0, 1.7);
    if (this.t > this.nextLook) { this.lookTo = Math.random() < .4 ? 0 : (Math.random() - .5) * 1.1; } if (!(this.t < this.nextLook)) this.nextLook = this.t + 2 + Math.random() * 3;
    ease('look', this.now === 'idle' ? this.lookTo : clamp(this.w * .35, -.4, .4), 2.2);
    this.blink -= dt; if (this.blink < -.14) this.blink = 1.5 + Math.random() * 4;
    this.pose();
    if (this.now === 'eat' && still && !this.food) { this.food = { s: 0 }; this.meal = this.t; }
    if (this.food && (k.sit || !this.food.s)) { const m = this.reachPoint, p = this.out(m[0], m[2]); this.food.at = [p[0], k.sit ? m[1] * this.s : 0, p[1]]; }
    if (this.food) { this.food.s = clamp(this.food.s + (this.now === 'eat' ? dt * 3 : -dt * 2), 0, 1); if (!this.food.s) this.food = null; }
  }
  /** Up the pole, onto the platform for a rest, and down again. `climb` counts the seconds; -1 is still on the way there. */
  climbing(dt, facing) {
    if (this.climb < 0) { if (facing && !this.feet.some(f => f.sw)) this.climb = 0; return; }
    const up = 4.5, over = 1, rest = 8, c = this.climb += dt, e = up + over + rest + over + up, half = c < e / 2 ? c : e - c, top = smooth(up, up + over, half); this.toy.busy = 1;
    if (c >= e) { this.climb = null; this.left = 0; Object.assign(this, { grip: 0, perch: 0, rise: 0, fore: 0 }); return; }
    this.grip = smooth(0, .6, half) * (1 - top); this.perch = top; this.rise = 1.75 * clamp((half - .5) / (up - .5), 0, 1) + .5 * top; this.fore = (.72 + this.k.reach * .62) * top;
  }
  /** Find how far to bend so that the mouth (or trunk tip) just touches the ground. */
  solveReach() {
    let lo = 0, hi = 2.6; const to = this.k.eatY || (this.k.upright ? .05 : .07); const ph = this.meal; this.meal = undefined;
    for (let i = 0; i < 18; i++) { this.bend = (lo + hi) / 2; this.eat = 1; this.pose(); const p = at(this.m[this.k.bone[this.k.mouth]], this.k.tip); p[1] > to ? lo = this.bend : hi = this.bend; this.reachPoint = p; }
    this.eat = 0; this.meal = ph;
  }
  pose() {
    const { k, walk, eat, sleep, t, afloat: sea } = this, P = {}, ph = this.phase * 2 * PI, breath = Math.sin(t * (sleep > .5 ? 1.1 : 1.7)), calm = 1 - Math.max(eat, sleep);
    const eye = this.blink < 0 || sleep > .5 ? .12 : 1; P['eye-1'] = P['eye1'] = [0, 0, 0, eye];
    const bite = this.meal === undefined ? 0 : t - this.meal, chew = Math.sin(bite * 7);
    // in water the body sinks to its floating line and tips with the slope of the shore
    const sink = d => -Math.min(k.float || 0, this.water(...this.out(d, 0))), fore = sink(k.reach * .6), aft = sink(-k.reach * .6), climb = this.pen.pool ? (this.pen.height(...this.out(k.reach * .5, 0)) - this.pen.height(...this.out(-k.reach * .5, 0))) / (k.reach * this.s) * (1 - sea) : 0, slope = clamp((fore - aft) / (k.reach * 1.2) + climb, -.75, .75) + this.tipped, stroke = this.swimT * 2 * PI;
    let y = -k.crouch * walk + k.bob * Math.cos(ph * 2) * walk + (fore + aft) / 2, x = 0, lean = 0, tuck = 0, sit = 0, e = eat;
    if (k.style === 'elephant') {
      const c = this.meal === undefined ? 0 : bite % 4.6 / 4.6, curl = eat * smooth(.22, .5, c) * smooth(.95, .72, c), down = eat * (1 - curl);
      P.neck = [0, this.look * .3 * calm, -.05 * walk - .1 * down * this.bend - .12 * sleep]; P.head = [0, this.look * .5 * calm, .05 * Math.sin(ph * 2) * walk - .14 * sleep + .04 * curl * chew - .12 * down * this.bend + .12 * sea];
      const sway = Math.sin(t * 1.1) * .06 + Math.sin(ph) * .07 * walk;
      [[.1, .22], [-.12, .3], [-.65, .1], [-1.15, -.2], [-1.25, -.35]].forEach(([in_, d], i) => P['trunk' + i] = [0, sway * (1 - eat), in_ * curl + d * down * .35 * this.bend + .07 * Math.sin(t * .9 - i * .8) * calm + (i > 2 ? .1 : 0) * calm + [.75, .6, .6, .35, .1][i] * sea]); // the trunk is its snorkel
      const flap = Math.sin(t * 1.3) * .5 + Math.sin(t * .47) * .5; P.earL = [0, .16 + .2 * flap * (1 - sleep), 0]; P.earR = [0, -.16 - .2 * flap * (1 - sleep), 0];
      P.tail0 = [.18 * Math.sin(t * 1.9), 0, 0]; P.tail1 = [.3 * Math.sin(t * 1.9 - .8), 0, 0];
    } else if (k.style === 'quad') {
      const [n0, n1, n2] = k.bend || [0, 0, 0], [r0, r1, r2] = k.rest, [s0, s1, s2] = k.swimNeck || [0, 0, 0], b = this.bend * eat, wave = (k.sway || .05) * walk, sw = (k.sway || .02) * sea * Math.sin(stroke);
      sit = k.sit ? Math.max(eat, k.sleepSit ? sleep : 0, this.perch) : 0; tuck = k.lie && !k.sleepSit ? sleep : 0; if (k.sit) e = 0;
      y += breath * .004 - tuck * (k.lie || 0) - (k.sit ? 0 : eat * (k.dip || 0)); const up = sit * (k.sit ? k.sit.lean : 0), g = k.sit ? 0 : 1, droop = k.sleepSit ? sleep * .5 : 0;
      P.chest = [0, wave * Math.sin(ph) + sw, -.12 * eat * g]; P.hips = [0, -wave * 1.2 * Math.sin(ph) - sw, 0];
      P.neck = [0, this.look * .45 * calm - sw, -.06 * walk - b * n0 * g - r0 * sleep + s0 * sea - up * .45 - droop]; if (k.bone.neck1) P.neck1 = [0, this.look * .2 * calm, -b * n1 * g - r1 * sleep + s1 * sea + .03 * Math.sin(ph * 2) * walk];
      P.head = [.04 * chew * eat * (bite > 0), this.look * .5 * calm - .25 * sleep * (k.lie ? 1 : 0), .05 * walk + eat * .05 * chew * (bite > 0) - b * n2 * g - r2 * sleep + s2 * sea - up * .4 - droop];
      for (let i = 0; i < k.tails; i++) P['tail' + i] = k.swish ? [(.12 + .15 * i) * Math.sin(t * 2.1 - i * .8), 0, 0] : [0, (.16 + .05 * i) * Math.sin(t * 1.5 - i * .9) * (1 - .7 * sleep) * (1 - sea) * (k.sway ? .3 : 1) + (k.lie ? .5 : 0) * tuck * (k.sway ? .3 : 1) + (k.sway || .1) * (walk * Math.sin(ph - .8 * i - .8) + 1.3 * sea * Math.sin(stroke - .9 * i - .6)), k.tailRest[i] * tuck + (k.sway ? 0 : .06 * Math.sin(t * .8 - i) - (i ? .1 : .35) * sea)];
      if (sit) { lean = up; const h = k.bones[k.bone.hips].joint, q = at(turn(k.bones[0].joint, [0, 0, lean]), h); x = (h[0] - q[0]) * sit; y += (mix(h[1], k.sit.seat, sit) - q[1]); }
    } else {
      const peck = this.meal === undefined ? 1 : .78 + .22 * Math.cos(bite * 2.6); e = eat * peck;
      P.neck = [0, this.look * .6 * calm - sleep * .5, -e * this.bend * .3 - .35 * sleep + .6 * sea]; P.head = [0, this.look * .8 * calm - .5 * sleep, -.55 * sleep + .06 * Math.sin(t * 1.4) * calm + .75 * sea];
      const open = .14 * walk + .06 + .25 * eat + .035 * breath; const beat = sea * (.55 + .6 * Math.sin(stroke * 1.6)); P.wingL = [open + beat, .5 * sea, 0]; P.wingR = [-open - beat, -.5 * sea, 0]; P.tail = [0, .08 * Math.sin(t * 2), 0]; const dive = Math.max(0, Math.sin(stroke * .22)); y -= sea * .18 * dive * dive; lean = -sea * (1.4 + .5 * dive * Math.cos(stroke * .22)); // glides on top, then a short dive
    }
    if (k.hops) { const u = (this.phase - k.duty) / (1 - k.duty); y += k.hops * Math.sin(PI * clamp(u, 0, 1)) * walk; lean -= k.bow[0] * walk + k.bow[1] * eat; P.tail0[2] += k.bow[1] * eat * 1.1 + .25 * walk * Math.sin(ph); P.armL = P.armR = [0, 0, .5 * eat - .5 * walk]; }
    if (this.play > .01) { const b = this.play, n = P.neck, h = P.head; P.neck = [n[0], n[1] + b * .16 * Math.sin(t * 2.3), n[2] + b * .1 * Math.sin(t * 3.4)]; P.head = [h[0] + b * .2 * Math.sin(t * 1.9), h[1] + b * .14 * Math.sin(t * 2.3 + .6), h[2] + b * .12 * Math.sin(t * 3.4 + .8)]; }
    lean += 1.15 * this.grip; const sw = (1 + k.duty) / 2 * 2 * PI;
    P.body = [k.roll * Math.cos(ph - sw) * walk, k.upright ? .1 * Math.sin(ph - sw) * walk : 0, (k.upright ? -.04 * walk - e * this.bend * .72 : .008 * Math.sin(ph * 2) * walk + slope) + lean];
    k.bones.forEach((b, i) => { if (b.parent >= 0 || !i) { const m = turn(b.joint, P[b.n], i ? b.joint : add(b.joint, [x, y + (k.upright ? 0 : breath * .002), 0])); this.m[i] = i ? mul(this.m[b.parent], m) : m; if (this.s < 1 && b.n === 'head') { const h = 1 + .45 * (1 - this.s), j = b.joint; this.m[i] = mul(this.m[i], [h, 0, 0, 0, 0, h, 0, 0, 0, 0, h, 0, j[0] * (1 - h), j[1] * (1 - h), j[2] * (1 - h), 1]); } } }); // young ones have big heads

    const mouth = k.sit && at(this.m[k.bone.head], k.tip); if (mouth) this.reachPoint = [mouth[0] + .06 * k.reach, mouth[1] - .04 * k.reach, 0];
    k.legs.forEach((l, i) => {
      const f = this.feet[i], [fx, fz] = this.into(f.p), s = Math.sign(l.toe[2]), hip = at(this.m[l.parent], l.hip);
      let toe = [fx + tuck * k.reach * .33, f.y - this.water(...f.p) + (this.pen.pool ? (this.pen.height(...f.p) - (this.up || 0)) / this.s : 0), fz + tuck * s * (l.front ? 0 : .075) * k.reach]; const foot = sub(l.ankle, l.toe), flat = Math.atan2(foot[1], foot[0]), long = len(sub(l.ankle, l.hip));
      // heel comes up as the foot falls behind, toes hang while it swings; lying down puts the whole foot on the ground
      const back = clamp((l.toe[0] - fx) / k.reach, 0, .6), la = (f.sw ? -.75 * Math.sin(PI * f.q) * (1 - f.q * .5) : 0) * (.4 + .6 * walk) * k.flex - back * .55 * k.flex + tuck * (PI - .22 - flat);
      let a = la; const go = (to, turned, w) => { toe = toe.map((v, i) => mix(v, to[i], w)); a = mix(a, turned, w); };
      if (sea) { const o = stroke * 1.1 + l.off * 2 * PI; k.upright ? go(at(this.m[l.parent], [l.toe[0] - .03, l.toe[1] + .01, l.toe[2]]), -2.3 + .2 * Math.sin(o), sea) : go(at(this.m[l.parent], [l.hip[0] + long * (.12 + .3 * Math.cos(o)), l.hip[1] - long * (.84 - .1 * Math.sin(o)), l.toe[2]]), -.5 - .4 * Math.sin(o), sea); }
      if (this.grip) { const L = long * .5, u = ((this.rise / L + l.off) % 1 + 1) % 1, slip = u < .7 ? -L * u : mix(-.7 * L, 0, (u - .7) / .3); go([k.reach * (u < .7 ? .6 : .54), hip[1] + (l.front ? long * .75 : -long * .3) + slip, s * (l.front ? .07 : .1) * k.reach * 2], l.front ? 1.2 : .9, this.grip); } // hands hold the pole while the body rises
      if (sit) { const nod = .5 + .5 * Math.sin(bite * 1.6); l.front ? go(eat > sleep ? [mouth[0] + .05 * k.reach, mouth[1] - (.16 + .22 * nod * (bite > 0)) * k.reach, s * .17 * k.reach] : [l.hip[0] + .1 * k.reach, 0, l.toe[2] * 1.1], eat > sleep ? 1.1 : 0, sit) : go([l.hip[0] + k.sit.legs * k.reach, .16 * k.reach, l.toe[2] * 1.5], 1.0, sit); }
      const c = Math.cos(a), q = Math.sin(a); let ankle = [toe[0] + c * foot[0] - q * foot[1], toe[1] + q * foot[0] + c * foot[1], toe[2] + foot[2]];
      const u0 = sub(l.knee, l.hip), d0 = sub(l.ankle, l.knee), a1 = len(u0), a2 = len(d0), line = sub(ankle, hip), dir = norm(line), d = clamp(len(line), Math.abs(a1 - a2) + .005, (a1 + a2) * .998);
      if (d < len(line) - 1e-6) { const fix = add(hip, dir, d); toe[0] += fix[0] - ankle[0]; toe[1] += fix[1] - ankle[1]; toe[2] += fix[2] - ankle[2]; ankle = fix; }
      const along = (a1 * a1 - a2 * a2 + d * d) / (2 * d), out = Math.sqrt(Math.max(0, a1 * a1 - along * along)), rest = norm(sub(l.ankle, l.hip));
      let pole = add(u0, rest, -dot(u0, rest)); pole = add(add(norm(pole), [0, 0, s], tuck * .7 + sit * .6), [0, l.front ? -1 : 0, 0], sit * 1.6); pole = norm(add(pole, dir, -dot(pole, dir)));
      const knee = add(add(hip, dir, along), pole, out);
      this.m[l.b] = align(u0, sub(knee, hip), l.hip, hip); this.m[l.b + 1] = align(d0, sub(ankle, knee), l.knee, knee); this.m[l.b + 2] = turn(l.toe, [0, 0, a], toe);
      f.stretch = Math.hypot(toe[0] - fx, toe[1] - f.y, toe[2] - fz) * (1 - tuck) * (1 - sit) * (this.climb >= 0 && this.climb !== null ? 0 : 1) * (this.deep || this.water(...f.p) || this.pen.pool && (this.base || this.pen.height(...f.p)) ? 0 : 1); // how far a foot on flat, dry land is off its spot
    });
  }
}
/** Who lives in a tank. x, z and yaw as for all animals; `y` is the height of the body's middle, `base` where the model stands. */
class Swimmer extends Animal {
  constructor(...a) { super(...a); Object.assign(this, { pitch: 0, bankT: 0, air: 6 + Math.random() * 12, jump: null, wantY: 0, sped: 1 }); this.deepen(); this.base = this.y = this.wantY; this.start('walk'); this.pose(); }
  solveReach() {}
  get canSwim() { return false; }
  get high() { return (this.pen.level || 0) - this.k.top * this.s * 1.15; }
  get lowest() { return (this.pen.level || 0) - DEPTH + this.k.top * this.s * 1.3 + .1; }
  deepen() { this.wantY = this.k.low && Math.random() < .8 ? this.lowest : mix(this.lowest, this.high, Math.random()); }
  start(now) {
    this.now = now === 'sleep' || now === 'swim' || now === 'idle' ? 'walk' : now; this.there = false; this.left = this.now === 'walk' ? 14 : 9; const t = this.now === 'play' && this.pen.toys[Math.random() * this.pen.toys.length | 0]; if (this.now === 'play' && !t) return this.start('walk');
    this.deepen(); if (this.now === 'eat') this.wantY = this.high; if (t) { this.toy = t; if (t.type === 'hoop') this.wantY = this.high; const [x, z] = centre(t); return this.go(this.pen.near(x, z)); } this.go(this.roam());
  }
  step(dt) {
    const k = this.k, P = this.pen; this.t += dt; this.left -= dt; this.blink -= dt; if (this.blink < -.14) this.blink = 2 + Math.random() * 5;
    if (!P.cells.length) return this.pose(); // the tank is gone
    while (this.path.length > 1 && Math.hypot(this.path[0][0] - this.x, this.path[0][1] - this.z) < .8) this.path.shift();
    const [gx, gz] = this.path[0] || this.goal, dx = gx - this.x, dz = gz - this.z, far = Math.hypot(dx, dz);
    if (k.air) { this.air -= dt; if (this.air < 0) this.wantY = this.high + k.top * this.s * .45; if (this.air < -3) { this.air = 12 + Math.random() * 14; this.deepen(); } } // up to breathe
    if (this.path.length < 2 && far < this.reach * .7 + .3) { if (this.now === 'play' && this.left > 0 || this.now === 'eat' && this.left > 0) { const t = this.now === 'play' ? centre(this.toy) : this.goal, a = Math.random() * 6.3; this.path = [P.near(t[0] + Math.cos(a) * 2, t[1] + Math.sin(a) * 2)]; } else this.start(Math.random() < .3 && P.toys.length ? 'play' : 'walk'); }
    else if (this.left < -12) this.start('walk');
    let a = wrap(Math.atan2(-dz, dx) - this.yaw), slow = 1;
    for (const o of this.mates) if (o !== this && o.y !== undefined) { const u = this.x - o.x, w = this.z - o.z, d = Math.hypot(u, w), r = (this.reach + o.reach) * .85, h = Math.abs(this.y - o.y); if (d > r || h > (k.top + o.k.top) * 1.6 || this.jump) continue; const side = wrap(Math.atan2(-w, u) - this.yaw), push = 1 - d / r; a = clamp(a + Math.sign(side || 1) * push * 1.6, -PI, PI); this.wantY = clamp(this.wantY + (this.y >= o.y ? 1 : -1) * push * dt * 3, this.lowest, this.high); if (Math.abs(side) > 1.9) slow = Math.min(slow, .35 + .65 * d / r); }
    const cos = Math.cos(this.yaw), sin = Math.sin(this.yaw), run = 3 + this.reach * 1.5;
    const door = this.home?.door; if (k.jumps && this.s === 1 && !(door && [0, run].some(r => { const [a, b] = middle(door[1], door[2]); return Math.hypot(this.x + cos * r - a, this.z - sin * r - b) < 2.2; })) && !this.jump && this.t > (this.nextJump ||= this.t + 6 + Math.random() * 20) && this.y > this.high - .5 && this.v > k.speed * .5 && P.clear([this.x, this.z], [this.x + cos * run, this.z - sin * run]) && P.can(this.x + cos * run, this.z - sin * run)) { this.jump = { v: 4.4 + Math.random() }; this.nextJump = 0; }
    const speed = this.jump ? 2.6 : k.speed * (this.now === 'eat' ? .5 : this.now === 'play' ? 1.15 : .8) * smooth(2.4, .3, Math.abs(a)) * slow + .12 * k.speed; this.v += clamp(speed - this.v, -2 * dt, 1.6 * dt * (this.jump ? 4 : 1));
    this.w += clamp((this.jump ? 0 : clamp(a * 1.5, -k.turnRate, k.turnRate)) - this.w, -k.turnRate * dt * 3, k.turnRate * dt * 3); this.yaw += this.w * dt;
    const ok = (x, z) => P.can(x, z), x = this.x + cos * this.v * this.s ** .5 * dt, z = this.z - sin * this.v * this.s ** .5 * dt;
    if (ok(x, z)) { this.x = x; this.z = z; } else if (!ok(this.x, this.z)) { const [u, w] = P.near(this.x, this.z), d = Math.hypot(u - this.x, w - this.z) || 1, m = Math.min(d, dt); this.x += (u - this.x) / d * m; this.z += (w - this.z) / d * m; } else { if (ok(x, this.z)) this.x = x; else if (ok(this.x, z)) this.z = z; this.v *= 1 - 2 * dt; if (Math.random() < dt) this.go(this.roam()); }
    let vy; if (this.jump) { vy = this.jump.v; this.jump.v -= 9.8 * dt; if (this.jump.v < 0 && this.y < this.high - .3) { this.jump = null; this.wantY = this.high - .6; } } else vy = clamp((this.wantY - this.y) * .9, -.55 * k.speed, .5 * k.speed);
    this.vy = this.jump ? vy : mix(this.vy || 0, vy, Math.min(1, dt * 3)); this.y = Math.max(this.lowest, this.y + this.vy * dt); this.base = this.y;
    const ease = (n, to, q) => this[n] += (to - this[n]) * Math.min(1, dt * q); ease('pitch', clamp(Math.atan2(this.vy, Math.max(this.v, .6)), -1, 1), this.jump ? 9 : 3); ease('bankT', -this.w / k.turnRate * k.bank, 3); this.swimT += dt * k.beat * (.35 + .9 * this.v / k.speed); this.pose();
  }
  pose() {
    const { k } = this, P = {}, s = (this.swimT || 0) * 2 * PI, eye = this.blink < 0 ? .12 : 1; P['eye-1'] = P['eye1'] = [0, 0, 0, eye]; const bend = clamp((this.w || 0) / k.turnRate, -1, 1) * .16; P.body = [this.bankT || 0, 0, this.pitch || 0];
    if (k.wave === 'up' || k.wave === 'side') { const up = k.wave === 'up'; for (let i = 0; i < 4; i++) { const q = k.amp * (.45 + i * .3) * Math.sin(s - i * .8); P['tail' + i] = up ? [0, -bend, q] : [0, q - bend, 0]; } P.head = up ? [0, bend, -.35 * k.amp * Math.sin(s + .6)] : [0, bend - .3 * k.amp * Math.sin(s + .9), 0]; const f = .12 * Math.sin(s * .5); P.finL = [f, 0, 0]; P.finR = [-f, 0, 0]; }
    else if (k.wave === 'wing') { const a = k.round ? .28 : .42, q = a * Math.sin(s), e = a * 1.1 * Math.sin(s - .9); P.wingL = [q, 0, 0]; P.wingR = [-q, 0, 0]; P.endL = [e, 0, 0]; P.endR = [-e, 0, 0]; for (let i = 0; i < 3; i++) P['tail' + i] = [0, -bend + .06 * Math.sin(s * .5 - i), .05 * Math.sin(s - i)]; }
    else { const q = .55 * Math.sin(s), f = .3 * Math.cos(s); P.finL = [q, -f, .3 * Math.cos(s)]; P.finR = [-q, f, .3 * Math.cos(s)]; const b = .2 * Math.sin(s + 1); P.backL = [b, bend, 0]; P.backR = [-b, bend, 0]; P.head = [0, bend * 2, -.5 * (this.pitch || 0)]; }
    k.bones.forEach((b, i) => { const m = turn(b.joint, P[b.n]); this.m[i] = i ? mul(this.m[b.parent], m) : m; });
  }
}
const LIVE = (k, ...a) => new (k.wave ? Swimmer : Animal)(k, ...a);
const MAKERS = [elephant, giraffe, zebra, lion, tiger, tapir, komodo, orangutan, polarBear, penguin, panda, redPanda, rhino, cheetah, gorilla, jaguar, brownBear, wolf, snowLeopard, reindeer, hippo, ostrich, tortoise, crocodile, flamingo, bison, moose, arcticFox, dolphin, seaLion, seaTurtle, orca, reefShark, manta, riverDolphin, giantOtter, arapaima, manatee, stingray, camel, oryx, kangaroo, cassowary, capybara, anteater, lynx, walrus]; // same order as KINDS in game.js
/** The look of young ones, and of females where the second value is true. */
const PLAIN = { Lion: true, Moose: true, Elephant: false, Reindeer: false, Walrus: false }, plain = i => { bare = true; try { return MAKERS[i](); } finally { bare = false; } };
