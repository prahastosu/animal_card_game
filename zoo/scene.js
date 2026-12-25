/* The zoo around the animals: ground, plants, fences, visitors, food, and the graphics card. */
'use strict';
const TILE = 2, WEST = -COLS, NORTH = -ROWS, LAND = [-36, -28, 36, 28], TEX = 16; // metres; texture pixels per metre
const boxOf = p => [WEST + p.x0 * TILE, NORTH + p.z0 * TILE, WEST + (p.x1 + 1) * TILE, NORTH + (p.z1 + 1) * TILE];
/** The pool of a pen on the map: middle x, middle z, half width, half depth. */
const poolOf = p => { const [x, z, a, b] = Zoo.pool(p); return [boxOf(p)[0] + x, boxOf(p)[1] + z, a, b]; };
/** Where animals of a kind may walk and swim in a pen. */
const homeOf = (p, k) => { const [x0, z0, x1, z1] = boxOf(p), m = k.room, deep = z1 - z0, back = p.pool ? Zoo.pool(p)[3] * 2 + 1.5 : deep > m * 2 + 5 ? 2 : 0; return { box: [x0, z0, x1, z1], pool: Zoo.canSwim(p, k) ? poolOf(p) : null, roam: [x0 + m, z0 + back + m, x1 - m, z1 - m] }; };

const PAL = (o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, v.map(rgb)])))({ grass: ['#5f8f3a', '#7fae4a', '#94bd58'], dry: ['#b8a052', '#cdb868', '#dccb84'], dirt: ['#a97e50', '#bb9162', '#c8a374'], jungle: ['#3f7432', '#55903d', '#6da84a'], snow: ['#d3e2ee', '#e9f2f8', '#ffffff'], stone: ['#c9b48c', '#d9c6a0', '#e5d6b5'], mortar: ['#a89168'], water: ['#3f9fc4', '#1f6fa0', '#3f8f8a', '#23605f'], shore: ['#8a7145', '#bfe3f2'] });
/** Paint part of the ground (in metres) as texture pixels. Alpha 128 marks water. */
function ground(zoo, x0, z0, x1, z1) {
  const i0 = Math.max(0, Math.floor((x0 - LAND[0]) * TEX)), j0 = Math.max(0, Math.floor((z0 - LAND[1]) * TEX)), W = Math.min((LAND[2] - LAND[0]) * TEX, Math.ceil((x1 - LAND[0]) * TEX)) - i0, H = Math.min((LAND[3] - LAND[1]) * TEX, Math.ceil((z1 - LAND[1]) * TEX)) - j0, px = new Uint8Array(W * H * 4);
  const pools = new Map(zoo.pens.filter(p => p.pool).map(p => [p, poolOf(p)])); let pen, tile = -1;
  for (let j = 0, q = 0; j < H; j++) for (let i = 0; i < W; i++, q += 4) {
    const x = LAND[0] + (i0 + i) / TEX, z = LAND[1] + (j0 + j) / TEX, tx = Math.floor((x - WEST) / TILE), tz = Math.floor((z - NORTH) / TILE), t = noise(x * .45, z * .45) * .35 + noise(x * 1.9, z * 1.9, 5) * .35 + hash(i0 + i, j0 + j, 3) * .3, fine = hash(i0 + i, j0 + j, 3);
    const three = p => t < .5 ? blend(p[0], p[1], t * 2) : blend(p[1], p[2], t * 2 - 1); let c, a = 255;
    if (tile !== tz * 99 + tx) { tile = tz * 99 + tx; pen = zoo.penAt(tx, tz); }
    if (zoo.hasPath(tx, tz) || tz >= ROWS && Math.abs(tx - GATE[0]) < 2) {
      const row = Math.floor(z * 2), u = x * 1.4 + (row % 2) * .5, joint = (z * 2 % 1 + 1) % 1 < .1 || (u % 1 + 1) % 1 < .07; c = joint ? PAL.mortar[0] : shade(three(PAL.stone), .93 + .12 * hash(Math.floor(u), row, 9)); // stone slabs
    } else if (pen) {
      c = pen.land === 'snow' ? three(PAL.snow) : pen.land === 'savanna' ? blend(three(PAL.dry), three(PAL.dirt), smooth(.45, .58, noise(x * .33 + 9, z * .33) + fine * .08)) : blend(three(pen.land === 'forest' ? PAL.grass : PAL.jungle), three(PAL.dirt), smooth(.6, .7, noise(x * .5 + 3, z * .5) + fine * .07));
      const o = pools.get(pen); if (o) { const d = Math.hypot((x - o[0]) / o[2], (z - o[1]) / o[3]) + (noise(x * 1.1, z * 1.1, 8) - .5) * .22, g = pen.land === 'snow' || pen.land === 'savanna' ? 0 : 2; if (d < 1) { c = blend(PAL.water[g], PAL.water[g + 1], smooth(1, .45, d)); a = 128; } else if (d < 1.13) c = blend(PAL.shore[pen.land === 'snow' ? 1 : 0], c, smooth(1.02, 1.13, d)); }
    } else c = three(PAL.grass);
    for (let k = 0; k < 3; k++) px[q + k] = clamp(c[k] * 255, 0, 255); px[q + 3] = a;
  }
  return { i: i0, j: j0, W, H, px };
}

/** Everything that can be put into a mesh. */
function garden(g) {
  const W = rgb;
  /** A cloud of small leaves over a few ellipsoids [x,y,z,rx,ry,rz]. */
  const leaves = (blobs, n, size, dark, light) => { for (const [x, y, z, rx, ry, rz] of blobs) for (let i = 0; i < n; i++) {
    const a = rnd(2 * PI), u = rnd(-.75, 1), r = Math.sqrt(1 - u * u), d = [r * Math.cos(a), u, r * Math.sin(a)], s = rnd(.72, 1.05), p = [x + d[0] * rx * s, y + d[1] * ry * s, z + d[2] * rz * s], e = norm([rnd(-1, 1), rnd(-.5, .5), rnd(-1, 1)]), f = norm(cross(e, d));
    g.tri(add(p, e, size), add(p, e, -size), add(p, f, size * 1.5), shade(blend(dark, light, clamp(u * .5 + .4 + rnd(-.25, .25), 0, 1)), .7 + .3 * s), norm(add(d, [0, .5, 0])));
  } };
  const acacia = (x, z, s) => { const b = W('#7d5b3c'); g.limb([x, 0, z], [x + .15 * s, 2 * s, z], .2 * s, .13 * s, b); const tops = [[1.5, 3.7, .5], [-1.4, 3.9, -.4], [.2, 4.1, -1.3], [.3, 3.8, 1.3]]; for (const [a, h, c] of tops) g.limb([x + .15 * s, 1.95 * s, z], [x + a * s, h * s, z + c * s], .11 * s, .05 * s, b); leaves(tops.map(([a, h, c]) => [x + a * s, (h + .15) * s, z + c * s, 1.45 * s, .42 * s, 1.35 * s]), 330, .13 * s, W('#4f7030'), W('#a3b74f')); };
  const tree = (x, z, s) => { const b = W('#6a4a30'); g.limb([x, 0, z], [x, 2.6 * s, z], .24 * s, .15 * s, b); leaves([[0, 3.6, 0, 1.3, 1.1, 1.3], [.8, 2.9, .4, .95, .8, .95], [-.75, 3, -.4, 1, .8, .95], [.1, 2.9, -.8, .9, .8, .9]].map(o => o.map((v, i) => v * s + (i === 0 ? x : i === 2 ? z : 0))), 360, .12 * s, W('#2f5f27'), W('#86b745')); };
  const frond = (p, a, l, w, up, col) => { let q = p, h = up; const side = [-Math.sin(a), 0, Math.cos(a)]; for (let i = 0; i < 6; i++) { const n = add(q, [Math.cos(a) * Math.cos(h), Math.sin(h), Math.sin(a) * Math.cos(h)], l / 6), r = t => w * Math.sin(PI * (.12 + .88 * t)), A = r(i / 6), B = r((i + 1) / 6), c = shade(col, rnd(.85, 1.12)); for (const s of [-1, 1]) g.quad(q, add(add(q, side, A * s), [0, -A * .35, 0]), add(add(n, side, B * s), [0, -B * .35, 0]), n, shade(c, s > 0 ? 1.08 : .86), norm([side[0] * s * .5, 1, side[2] * s * .5])); q = n; h -= .36; } };
  const palm = (x, z, h) => { let p = [x, 0, z]; for (let i = 0; i < 6; i++) { const n = [x + .07 * i * i * .4, (i + 1) * h / 6, z]; g.limb(p, n, .17 - i * .012, .15 - i * .012, W(i % 2 ? '#8b6a45' : '#7a5b3a')); p = n; } for (let i = 0; i < 11; i++) frond(p, i / 11 * 2 * PI + rnd(.2), 2.1, .3, rnd(.35, .95), W(i % 2 ? '#4f9036' : '#6aa93f')); };
  const fern = (x, z, s, c = '#4c8d35') => { for (let i = 0; i < 9; i++) frond([x, .05, z], i / 9 * 2 * PI + rnd(.4), s, s * .13, rnd(.8, 1.25), W(c)); };
  const tuft = (x, z, s, c) => { for (let i = 0; i < 9; i++) { const a = rnd(2 * PI), r = rnd(.1) * s, b = [x + Math.cos(a) * r, 0, z + Math.sin(a) * r], w = [-Math.sin(a) * .035 * s, 0, Math.cos(a) * .035 * s]; g.tri(add(b, w), add(b, w, -1), [x + Math.cos(a) * s * .5, rnd(.5, 1) * s, z + Math.sin(a) * s * .5], shade(c, rnd(.8, 1.15)), [0, 1, 0]); } };
  const rock = (x, z, s, a = '#8d8578', b = '#b5ac9b') => { const l = Array.from({ length: 4 }, (_, i) => { const p = [x + rnd(-.6, .6) * s, rnd(.1, .4) * s, z + rnd(-.5, .5) * s]; return { b: 0, a: p, c: add(p, [rnd(-.3, .3) * s, 0, rnd(-.3, .3) * s]), ra: rnd(.35, .6) * s, rb: rnd(.3, .5) * s, w: 1, k: .15 * s }; }); sculpt(g, l, .11 * Math.sqrt(s), ([x, y, z], n) => blend(W(a), W(b), clamp(n[1] * .6 + noise(x * 5, y * 5, z * 5) * .6, 0, 1)), .1, (x, y, z) => (noise(x * 3, y * 3, z * 3) - .5) * .28 * s); };
  const rails = (h, posts, rail, ys, r, gap) => (a, b, c, d) => { const L = Math.hypot(c - a, d - b), n = Math.round(L / gap); for (let i = 0; i < n; i++) g.limb([mix(a, c, i / n), 0, mix(b, d, i / n)], [mix(a, c, i / n), h, mix(b, d, i / n)], .1, .09, W(posts)); for (const y of ys) for (let i = 0; i < n; i++) g.limb([mix(a, c, i / n), y, mix(b, d, i / n)], [mix(a, c, (i + 1) / n), y, mix(b, d, (i + 1) / n)], r, r, W(rail), 5); };
  const wood = rails(1.35, '#7a5634', '#a57a4c', [.5, 1.1], .075, 2), wire = rails(2.3, '#4c5a52', '#87968c', [.4, .95, 1.5, 2.05], .028, 2);
  const wall = (a, b, c, d) => { const w = Math.abs(c - a), l = Math.abs(d - b); g.box((a + c) / 2, 0, (b + d) / 2, w + .25, .62, l + .25, W('#b9c6cf')); g.box((a + c) / 2, .62, (b + d) / 2, w + .4, .1, l + .4, W('#eef4f7')); };
  const bamboo = (x, z) => { for (let i = 0; i < 9; i++) { const a = x + rnd(-.8, .8), b = z + rnd(-.6, .6), h = rnd(2.2, 3.6), t = [a + rnd(-.3, .3), h, b + rnd(-.3, .3)]; g.limb([a, 0, b], t, .05, .035, W(i % 2 ? '#8fae4a' : '#a9bf5e'), 5); for (let k = 0; k < 5; k++) frond([mix(a, t[0], .5 + k * .12), h * (.5 + k * .12), mix(b, t[2], .5 + k * .12)], rnd(2 * PI), .75, .07, .5, W('#6a9a3a')); } };
  return { acacia, tree, palm, fern, tuft, rock, wood, wire, wall, bamboo };
}
const HUNTED = new Set(['Lion', 'Tiger', 'Orangutan']); // these get a high wire fence
const wired = p => p.animals.some(a => HUNTED.has(KINDS[a.kind].name));
/** Fence and plants of one pen. The same pen always looks the same. */
function penMesh(p) {
  seed = 7 + p.x0 * 311 + p.z0 * 9973; const g = new Mesh(), o = garden(g), e = .1, [x0, z0, x1, z1] = boxOf(p).map((v, i) => i < 2 ? v + e : v - e), w = x1 - x0, s = clamp(w / 16, .5, 1), rail = p.land === 'snow' ? o.wall : wired(p) ? o.wire : o.wood, open = !p.pool && z1 - z0 > 9;
  for (const [a, b, c, d] of [[x0, z0, x1, z0], [x1, z0, x1, z1], [x1, z1, x0, z1], [x0, z1, x0, z0]]) rail(a, b, c, d);
  if (p.land === 'savanna') { o.acacia(x0 + 1, z0 + .9, s * .85); if (w > 9) o.rock(x1 - 1, z0 + .9, .6, '#9c7d58', '#cdb088'); if (open && w > 13) o.acacia(x1 - 3, z0 + 1, .7); }
  if (p.land === 'jungle') { o.palm(x0 + .9, z0 + .9, 2.2 + s * 1.2); if (w > 9) { o.palm(x1 - .9, z0 + .8, 2.6); o.fern(x0 + .8, z1 - .8, .6); } if (open) o.fern((x0 + x1) / 2, z0 + 1, .9, '#5da03c'); }
  if (p.land === 'snow') { o.rock(x0 + 1, z0 + .9, .7, '#a9cbe0', '#ffffff'); if (w > 9) o.rock(x1 - 1, z0 + .9, .8, '#a9cbe0', '#ffffff'); }
  if (p.land === 'forest') { o.bamboo(x0 + 1.2, z0 + .9); if (w > 9) o.bamboo(x1 - 1.3, z0 + .9); if (open) o.tree((x0 + x1) / 2, z0 + 1, .7); }
  if (p.land !== 'snow') { const l = p.pool && poolOf(p), c = rgb({ savanna: '#c9b560', jungle: '#5a9c3a', forest: '#86b54c' }[p.land]); for (let i = w * (z1 - z0) / 9; i > 0; i--) { const x = rnd(x0 + .3, x1 - .3), z = rnd(z0 + .3, z1 - .3); if (!l || Math.hypot((x - l[0]) / l[2], (z - l[1]) / l[3]) > 1.2) o.tuft(x, z, p.land === 'savanna' ? .42 : .3, c); } }
  return g;
}
/** Grass on tiles that hold nothing. */
function grassMesh(zoo) { const g = new Mesh(), o = garden(g), c = rgb('#86b54c'); seed = 11; for (let z = 0; z < ROWS; z++) for (let x = 0; x < COLS; x++) { const a = rnd(.2, 1.8), b = rnd(.2, 1.8); if (rnd() < .6 && !zoo.hasPath(x, z) && !zoo.penAt(x, z)) o.tuft(WEST + x * TILE + a, NORTH + z * TILE + b, .3, c); } return g; }
/** Trees around the land, the outer fence and the gate. */
function edgeMesh() {
  seed = 5; const g = new Mesh(), o = garden(g), a = WEST - .3, b = NORTH - .3, c = -WEST + .3, d = -NORTH + .3, gx = WEST + GATE[0] * TILE + 1;
  for (const f of [[a, b, c, b], [c, b, c, d], [c, d, gx + 3, d], [gx - 3, d, a, d], [a, d, a, b]]) o.wood(...f);
  for (const s of [-1, 1]) { g.box(gx + s * 2.6, 0, d, .8, 3.1, .8, rgb('#b98a56')); g.box(gx + s * 2.6, 3.1, d, 1.1, .25, 1.1, rgb('#8f3f2f')); } g.box(gx, 2.5, d, 5, .65, .3, rgb('#2f7a4a')); g.box(gx, 2.62, d, 4.4, .4, .36, rgb('#f5d36a'));
  for (let i = 0; i < 40; i++) { const side = i % 4, t = rnd(-1, 1), x = side < 2 ? t * 34 : (side === 2 ? -1 : 1) * rnd(31, 34), z = side < 2 ? (side ? 1 : -1) * rnd(24, 26.4) : t * 26; if (Math.abs(x - gx) > 5 || z < 0) o.tree(x, z, rnd(.9, 1.2)); }
  return g;
}

/* ===== visitors: bones are 0 body, 1 and 2 legs, 3 and 4 arms ===== */
const LOOKS = [['#d94f45', '#38465e', '#4a2f1c', '#e8b48c'], ['#3f7fc4', '#c9b48c', '#1f1a18', '#8d5a3a'], ['#f0b93a', '#4b5a3c', '#8a4b22', '#f0c8a4'], ['#5aa866', '#5b4a7a', '#d9b56a', '#e8b48c'], ['#e98bb0', '#e9e4da', '#2b1d16', '#c08a5e'], ['#f4f1ea', '#a8453a', '#77736d', '#f0c8a4']];
function person([shirt, legs, hair, skin]) {
  const g = new Mesh(), S = rgb(skin), T = rgb(shirt), part = (bone, make) => { const n = g.b.length; make(); for (let i = n; i < g.b.length; i += 8) g.b[i] = bone; };
  for (const s of [-1, 1]) { part(s < 0 ? 1 : 2, () => { g.limb([0, .84, s * .09], [0, .08, s * .1], .1, .065, rgb(legs)); g.ball([.05, .05, s * .1], [.13, .06, .065], rgb('#3a2c24'), 0, 6); }); part(s < 0 ? 3 : 4, () => { g.limb([0, 1.33, s * .21], [.02, 1.02, s * .25], .062, .05, T); g.limb([.02, 1.02, s * .25], [.06, .78, s * .24], .045, .04, S); }); }
  part(0, () => { g.ball([0, 1.1, 0], [.14, .32, .2], T, 0, 8); g.limb([0, 1.36, 0], [0, 1.48, 0], .06, .06, S); g.ball([.01, 1.58, 0], [.12, .145, .12], S, 0, 8); g.ball([-.025, 1.63, 0], [.13, .13, .135], rgb(hair), 0, 8); });
  return g;
}
/** Bones of a walking visitor; `go` is 0 when standing. */
const stride = (out, phase, go) => { const s = Math.sin(phase) * .55 * go; out.set(ONE); [[0, .84, 0, s], [0, .84, 0, -s], [0, 1.33, 0, -s * .8], [0, 1.33, 0, s * .8]].forEach(([x, y, z, a], i) => out.set(turn([x, y, z], [0, 0, a]), 16 * i + 16)); return out; };

const FOOD = { // hay, meat and so on; `pole` lifts the giraffe's leaves
  pole() { const g = new Mesh(); g.limb([0, 0, 0], [0, 2.95, 0], .07, .06, rgb('#7a5634')); g.limb([0, 2.9, 0], [0, 3.02, 0], .1, .4, rgb('#8d6540'), 10); return g; },
  hay() { const g = new Mesh(); for (let i = 0; i < 420; i++) { const a = rnd(2 * PI), r = Math.sqrt(rnd()) * .62, p = [Math.cos(a) * r, (1 - r / .7) * rnd(.42), Math.sin(a) * r], d = norm([rnd(-1, 1), rnd(-.2, .5), rnd(-1, 1)]); g.tri(p, add(p, [.03, .03, 0]), add(p, d, .3), shade(rgb('#d9b94f'), rnd(.7, 1.15)), [0, 1, 0]); } return g; },
  meat() { const g = new Mesh(); g.ball([.03, .06, 0], [.13, .07, .1], n => blend(rgb('#a52a2a'), rgb('#e07a6a'), smooth(.4, .9, n[1]))); g.limb([.1, .06, .02], [.26, .07, .06], .018, .018, rgb('#f3ead6')); g.ball([.27, .075, .06], .03, rgb('#f3ead6')); return g; },
  leaves() { const g = new Mesh(); for (let i = 0; i < 170; i++) { const a = rnd(2 * PI), q = Math.sqrt(rnd()) * .42, p = [Math.cos(a) * q, .04 + (1 - q / .45) * rnd(.34), Math.sin(a) * q], d = norm([rnd(-1, 1), rnd(-.2, .6), rnd(-1, 1)]); g.tri(add(p, d, -.13), add(p, [d[2], .2, -d[0]], .06), add(p, d, .13), shade(rgb(i % 3 ? '#5f9a35' : '#8fbf4a'), rnd(.8, 1.15)), [0, 1, 0]); } return g; },
  bamboo() { const g = new Mesh(); g.limb([0, -.24, -.05], [.03, .3, .05], .022, .018, rgb('#9ab552'), 6); for (let i = 0; i < 9; i++) { const a = rnd(2 * PI), p = [.02, rnd(.08, .32), .03], e = add(p, [Math.cos(a), rnd(-.1, .5), Math.sin(a)], .22); g.tri(add(p, [0, .035, 0]), add(p, [0, -.035, 0]), e, shade(rgb('#6f9f3c'), rnd(.8, 1.2)), [0, 1, 0]); } return g; },
  fruit() { const g = new Mesh(); g.ball([.02, 0, 0], .075, n => blend(rgb('#d98a1c'), rgb('#ffc640'), smooth(-.4, .9, n[1]))); g.limb([.02, .07, 0], [.02, .1, .01], .01, .008, rgb('#5a3d22'), 5); return g; },
  fish() { const g = new Mesh(); g.ball([.02, .03, 0], [.045, .025, .11], n => n[1] > .3 ? rgb('#6d8fb0') : rgb('#dfe8ee')); g.tri([.02, .03, .09], [-.03, .035, .17], [.07, .035, .17], rgb('#6d8fb0'), [0, 1, 0]); return g; },
};

/* ===== shaders ===== */
const VS = `#version 300 es
layout(location=0) in vec3 p; layout(location=1) in vec3 n; layout(location=2) in vec3 c; layout(location=3) in uvec4 j; layout(location=4) in vec4 w;
uniform mat4 cam, world, bones[36]; uniform vec3 sun; uniform highp int mode; out vec3 vn, vc, vr;
void main(){ mat4 m = world * (bones[j.x]*w.x + bones[j.y]*w.y + bones[j.z]*w.z + bones[j.w]*w.w); vec4 q = m * vec4(p,1.); q /= q.w;
 if(mode==1){ q.xyz -= sun * (max(q.y,0.)/sun.y); q.y = .02; } vn = mat3(m)*n; vc = c; vr = p; gl_Position = cam*q; }`;
const FS = `#version 300 es
precision highp float; in vec3 vn, vc, vr; uniform vec3 sun; uniform highp int mode; uniform float grain; out vec4 o;
float h(vec3 p){ p = fract(p*.3183+.1); p *= 17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
void main(){ if(mode==1){ o = vec4(.08,.1,.2,.34); return; } vec3 n = normalize(vn); float d = dot(n,sun), l = smoothstep(-.35,1.,d);
 vec3 light = mix(vec3(.42,.45,.6), vec3(1.2,1.13,.98), l) + vec3(.06,.05,.02)*max(n.y,0.); o = vec4(vc*light*(1.+(h(floor(vr*grain))-.5)*.13),1.); if(mode==2) o = vec4(mix(o.rgb,vec3(.1,.36,.44),.55),.5); }`;
const GVS = `#version 300 es
layout(location=0) in vec3 p; uniform mat4 cam; uniform vec4 land; out vec2 uv, xz; void main(){ xz=p.xz; uv=(p.xz-land.xy)/(land.zw-land.xy); gl_Position=cam*vec4(p,1.); }`;
const GFS = `#version 300 es
precision highp float; in vec2 uv, xz; uniform sampler2D tex; uniform float t, grid; uniform vec4 wet[16], box, tint; uniform vec2 half_; out vec4 o;
void main(){ vec4 c = texture(tex,uv); if(c.a<.75){ float w = sin(xz.x*1.1+xz.y*3.4+sin(xz.x*.9-t*.5)*1.7+t*.6)*sin(xz.y*.8-xz.x*.6+sin(xz.y*1.3+t*.35)*1.5); c.rgb += smoothstep(.8,1.,w)*.16 + w*.035;
 for(int i=0;i<16;i++) if(wet[i].w>0.){ vec2 q = xz-wet[i].xy; float c1=cos(wet[i].z), s1=sin(wet[i].z), L=wet[i].w; q = vec2(c1*q.x-s1*q.y, s1*q.x+c1*q.y)/vec2(L,L*.5); // ripples around a swimmer
  float d = length(q); c.rgb += .3*smoothstep(1.9,.9,d)*smoothstep(.55,.95,sin(d*9.-t*4.+sin(q.x*5.)*.5)); } }
 if(grid>0. && abs(xz.x)<half_.x && abs(xz.y)<half_.y){ vec2 g = abs(fract((xz+half_)/2.+.5)-.5)*2.; c.rgb = mix(c.rgb, vec3(1.), .38*step(min(g.x,g.y),grid)); } // tile lines while building
 if(xz.x>box.x && xz.x<box.z && xz.y>box.y && xz.y<box.w){ vec2 e = min(xz-box.xy, box.zw-xz); c.rgb = mix(c.rgb, tint.rgb, min(e.x,e.y)<.16 ? .95 : tint.a); }
 o = vec4(c.rgb,1.); }`;
