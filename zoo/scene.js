/* The zoo around the animals: ground, plants, fences, visitors, food, and the graphics card. */
'use strict';
const LAND = [-52, -41, 52, 41], TEX = 16; // metres; texture pixels per metre
const PAL = (o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, v.map(rgb)])))({ grass: ['#5f8f3a', '#7fae4a', '#94bd58'], desert: ['#cfae72', '#dcc088', '#e8d3a2'], dry: ['#b8a052', '#cdb868', '#dccb84'], dirt: ['#a97e50', '#bb9162', '#c8a374'], jungle: ['#3f7432', '#55903d', '#6da84a'], snow: ['#d3e2ee', '#e9f2f8', '#ffffff'], stone: ['#c9b48c', '#d9c6a0', '#e5d6b5'], planks: ['#8f6a42', '#a57c50', '#b98f60'], sand: ['#dcc387', '#e6d19a', '#f0deb0'], mud: ['#5b3f28', '#6d4d32', '#7d5b3d'], mortar: ['#a89168'], water: ['#3f9fc4', '#1f6fa0', '#3f8f8a', '#23605f'], shore: ['#8a7145', '#bfe3f2'] });
/** Paint part of the ground (in metres) as texture pixels. Alpha 128 marks water. */
function ground(zoo, x0, z0, x1, z1) {
  const i0 = Math.max(0, Math.floor((x0 - LAND[0]) * TEX)), j0 = Math.max(0, Math.floor((z0 - LAND[1]) * TEX)), W = Math.min((LAND[2] - LAND[0]) * TEX, Math.ceil((x1 - LAND[0]) * TEX)) - i0, H = Math.min((LAND[3] - LAND[1]) * TEX, Math.ceil((z1 - LAND[1]) * TEX)) - j0, px = new Uint8Array(W * H * 4);
  const soil = (x, z) => x < 0 || z < 0 || x >= COLS || z >= ROWS ? 0 : zoo.wild[z * COLS + x] ? 1 : zoo.soil[z * COLS + x], wet = (x, z) => soil(x, z) === 1 ? 1 : 0; let pen, tile = -1, near = false;
  for (let j = 0, q = 0; j < H; j++) for (let i = 0; i < W; i++, q += 4) {
    const x = LAND[0] + (i0 + i) / TEX, z = LAND[1] + (j0 + j) / TEX, tx = Math.floor((x - WEST) / TILE), tz = Math.floor((z - NORTH) / TILE), fine = hash(i0 + i, j0 + j, 3), t = noise(x * .45, z * .45) * .35 + noise(x * 1.9, z * 1.9, 5) * .35 + fine * .3;
    const three = p => t < .5 ? blend(p[0], p[1], t * 2) : blend(p[1], p[2], t * 2 - 1); let c, a = 255;
    if (tile !== tz * 99 + tx) { tile = tz * 99 + tx; pen = zoo.penAt(tx, tz); near = false; for (let b = -1; b < 2; b++) for (let d = -1; d < 2; d++) if (soil(tx + d, tz + b)) near = true; }
    if (zoo.hasPath(tx, tz) || tx >= 0 && tx < COLS && zoo.built[tz * COLS + tx] === 1 || tz >= ROWS && Math.abs(tx - GATE[0]) < 2) {
      if (soil(tx, tz) === 1) { const v = (x * 1.6 % 1 + 1) % 1; c = v < .09 ? shade(PAL.planks[0], .6) : shade(three(PAL.planks), .94 + .1 * hash(Math.floor(x * 1.6), 4, 2)); } // a bridge
      else { const row = Math.floor(z * 2), u = x * 1.4 + (row % 2) * .5, joint = (z * 2 % 1 + 1) % 1 < .1 || (u % 1 + 1) % 1 < .07; c = joint ? PAL.mortar[0] : shade(three(PAL.stone), .93 + .12 * hash(Math.floor(u), row, 9)); } // stone slabs
    } else {
      const land = pen ? pen.land : zoo.terrain, icy = land === 'snow';
      c = icy ? three(PAL.snow) : land === 'savanna' ? blend(three(PAL.dry), three(PAL.dirt), smooth(.45, .58, noise(x * .33 + 9, z * .33) + fine * .08)) : pen ? blend(three(land === 'forest' ? PAL.grass : PAL.jungle), three(PAL.dirt), smooth(.6, .7, noise(x * .5 + 3, z * .5) + fine * .07)) : three(PAL[land]);
      if (near) {
        const w1 = (noise(x * 1.3, z * 1.3, 8) - .5) * .9, w2 = (noise(x * 1.3 + 40, z * 1.3, 8) - .5) * .9, s = soil(Math.floor((x + w1 - WEST) / TILE), Math.floor((z + w2 - NORTH) / TILE)); if (s > 1 && pen) c = three(s === 2 ? PAL.sand : PAL.mud);
        const u = (x - WEST) / TILE - .5, v = (z - NORTH) / TILE - .5, X = Math.floor(u), Z = Math.floor(v), f = u - X, g = v - Z, d = (wet(X, Z) * (1 - f) + wet(X + 1, Z) * f) * (1 - g) + (wet(X, Z + 1) * (1 - f) + wet(X + 1, Z + 1) * f) * g + (noise(x * 1.1, z * 1.1, 8) - .5) * .2, k = land === 'jungle' || land === 'forest' ? 2 : 0;
        if (d > .47) { c = blend(PAL.water[k], PAL.water[k + 1], smooth(.5, 1, d)); a = 128; } else if (d > .36) c = blend(c, PAL.shore[icy ? 1 : 0], smooth(.36, .46, d));
      }
    }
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
  const bush = (x, z, s, a, b, dots) => { leaves([[x, .42 * s, z, .55 * s, .42 * s, .55 * s], [x + .3 * s, .32 * s, z + .2 * s, .38 * s, .3 * s, .38 * s]], 170, .09 * s, W(a), W(b)); for (let i = 0; dots && i < 16; i++) { const t = rnd(2 * PI), r = .52 * s; g.ball([x + Math.cos(t) * r, rnd(.25, .75) * s, z + Math.sin(t) * r], .05 * s, W(dots), 0, 5); } };
  const pine = (x, z, s) => { g.limb([x, 0, z], [x, 1 * s, z], .17 * s, .14 * s, W('#5b4130')); for (let i = 0; i < 4; i++) { const y = (.7 + i * .8) * s, r = (1.15 - i * .26) * s; g.limb([x, y, z], [x, y + 1.05 * s, z], r, .04, W(i % 2 ? '#3d6b52' : '#345e49'), 9); g.limb([x, y + .42 * s, z], [x, y + 1.07 * s, z], r * .62, .04, W('#f1f6fa'), 9); } };
  const beam = (a, b, r, c = '#8a6238') => g.limb(a, b, r, r, W(c));
  const log = (x, z) => { beam([x - .8, .24, z - .2], [x + .8, .24, z + .25], .24, '#7a5636'); beam([x + .1, .3, z], [x + .35, .75, z - .3], .07, '#7a5636'); };
  const shelter = (x, z) => { for (const a of [-1, 1]) for (const b of [-1, 1]) beam([x + a * 1.5, 0, z + b * 1.4], [x + a * 1.5, 1.9 + (b < 0 ? .5 : 0), z + b * 1.4], .11, '#6d4c2f'); g.quad([x - 1.8, 2.55, z - 1.75], [x - 1.8, 1.85, z + 1.8], [x + 1.8, 1.85, z + 1.8], [x + 1.8, 2.55, z - 1.75], W('#b99a55'), [0, .95, .2]); g.quad([x - 1.8, 1.85, z + 1.8], [x - 1.8, 1.65, z + 1.8], [x + 1.8, 1.65, z + 1.8], [x + 1.8, 1.85, z + 1.8], W('#8f7440'), [0, 0, 1]); g.box(x, 0, z - 1.45, 3, 2.2, .12, W('#8d6a45')); g.box(x - 1.5, 0, z - .1, .1, 1.7, 2.6, W('#80603d')); g.box(x + .1, .01, z, 2.6, .07, 2.5, W('#d2b767')); };
  const frame = (x, z) => { for (const s of [-1, 1]) { beam([x + s * .72, 0, z], [x + s * .72, 3, z], .085); beam([x + s * .6, 0, z + .75], [x + s * .6, 2.2, z + .6], .06); beam([x + s * .6, 0, z - .75], [x + s * .6, 2.2, z - .6], .06); } for (let i = 0; i < 7; i++) g.box(x, 2.17, z - .66 + i * .22, 1.6, .08, .19, shade(W('#b88a55'), rnd(.88, 1.08))); beam([x - .72, 2.95, z], [x + .72, 2.95, z], .05); for (let i = 0; i < 6; i++) g.limb([x - .6 + i * .24, 2.95 - Math.sin(i / 6 * PI) * .3, z], [x - .36 + i * .24, 2.95 - Math.sin((i + 1) / 6 * PI) * .3, z], .03, .03, W('#d9c08a'), 5); };
  const swing = (x, z) => { for (const s of [-1, 1]) { beam([x - .55, 0, z + s * .85], [x, 2.3, z + s * .7], .07); beam([x + .55, 0, z + s * .85], [x, 2.3, z + s * .7], .07); } beam([x, 2.3, z - .85], [x, 2.3, z + .85], .08); };
  const scratch = (x, z) => { beam([x, 0, z], [x + .1, 1.55, z], .2, '#9a7148'); for (let i = 0; i < 5; i++) g.limb([x + .02, .35 + i * .22, z], [x + .025, .45 + i * .22, z], .215, .215, W('#d8c090'), 9); };
  const ice = (x, z) => { g.box(x, 0, z, .8, .62, .7, W('#bfe6f5')); g.box(x + .08, .62, z - .04, .5, .18, .44, W('#e6f7fd')); g.ball([x - .1, .35, z + .36], [.09, .05, .04], W('#7fa6bd'), 0, 6); };
  return { bush, pine, log, shelter, frame, swing, scratch, ice, frond, acacia, tree, palm, fern, tuft, rock, wood, wire, wall, bamboo };
}
/** One of everything that can be placed, standing at the origin. Two versions of each, made once. */
const MAKE = {
  acacia: (o, v) => o.acacia(0, 0, .8 + v * .12), thorn: o => o.bush(0, 0, .95, '#6b6a35', '#b5a857'), tallgrass: o => { for (let i = 0; i < 9; i++) o.tuft(rnd(-.7, .7), rnd(-.7, .7), rnd(.7, 1), rgb('#c2ac54')); },
  palm: (o, v) => o.palm(0, 0, 2.7 + v * .7), fig: (o, v) => o.tree(0, 0, .85 + v * .1), fern: o => { o.fern(-.2, .1, .9); o.fern(.45, -.35, .6, '#5da03c'); },
  oak: (o, v) => o.tree(0, 0, .72 + v * .1), bamboo: o => o.bamboo(0, 0), berry: o => o.bush(0, 0, .95, '#3a6e2c', '#7fb347', '#c43a4b'),
  pine: (o, v) => o.pine(0, 0, .85 + v * .15), sapling: o => o.pine(0, 0, .5), heather: o => { for (let i = 0; i < 8; i++) o.tuft(rnd(-.7, .7), rnd(-.7, .7), .35, rgb(i % 2 ? '#a77fb0' : '#7f9a6a')); },
  rock: (o, v) => o.rock(0, 0, .75 + v * .15), log: o => o.log(0, 0), shelter: o => o.shelter(0, 0), ball: o => {}, tyre: o => o.swing(0, 0), scratch: o => o.scratch(0, 0), frame: o => o.frame(0, 0), ice: o => o.ice(0, 0),
};
const made = new Map(), model = (type, v = 0) => { const key = type + v; if (!made.has(key)) { const keep = seed; seed = 77 + v * 13; const g = new Mesh(); MAKE[type](garden(g), v); made.set(key, g); seed = keep; } return made.get(key); };
/** Copy a model into a mesh at a place; the last part turns its front to one of SIDES. */
const stamp = (g, m, x, z, [c, d] = [1, 0]) => { const n = g.n; for (let i = 0; i < m.v.length; i += 9) g.v.push(m.v[i] * c - m.v[i + 2] * d + x, m.v[i + 1], m.v[i] * d + m.v[i + 2] * c + z, m.v[i + 3] * c - m.v[i + 5] * d, m.v[i + 4], m.v[i + 3] * d + m.v[i + 5] * c, m.v[i + 6], m.v[i + 7], m.v[i + 8]); for (const b of m.b) g.b.push(b); for (const i of m.i) g.i.push(i + n); };
const HUNTED = new Set(['Lion', 'Tiger', 'Orangutan', 'Cheetah', 'Gorilla', 'Jaguar', 'Brown bear', 'Grey wolf', 'Snow leopard', 'Crocodile', 'Arctic fox']); // these get a high wire fence
const wired = p => p.animals.some(a => HUNTED.has(KINDS[a.kind].name));
/** Fence, gate and everything placed in one pen. The same pen always looks the same. */
function penMesh(zoo, p) {
  seed = 7 + p.x0 * 311 + p.z0 * 9973; const g = new Mesh(), o = garden(g), e = .1, [x0, z0, x1, z1] = boxOf(p).map((v, i) => i < 2 ? v + e : v - e), high = p.land !== 'snow' && wired(p), rail = p.land === 'snow' ? o.wall : high ? o.wire : o.wood;
  for (const [a, b, c, d] of [[x0, z0, x1, z0], [x1, z0, x1, z1], [x1, z1, x0, z1], [x0, z1, x0, z0]]) rail(a, b, c, d);
  if (p.door) { const [i, x, z] = p.door, [a, b] = middle(i % COLS, i / COLS | 0), [c, d] = middle(x, z), mx = (a + c) / 2, mz = (b + d) / 2, side = b === d, h = high ? 2.3 : 1.4, col = rgb('#7f3d2b'); g.box(mx, .06, mz, side ? .26 : 1.3, h, side ? 1.3 : .26, col); g.box(mx, h * .45, mz, side ? .34 : 1.1, .12, side ? 1.1 : .34, rgb('#e0b45a')); } // the keeper's gate
  for (const t of p.things) if (t.type !== 'ball') stamp(g, model(t.type, hash(t.x, t.z, 4) > .5 ? 1 : 0), ...centre(t));
  if (p.land !== 'snow') { const c = rgb({ savanna: '#c9b560', jungle: '#5a9c3a', forest: '#86b54c' }[p.land]); for (const [x, z, i] of zoo.tiles(p)) { const a = rnd(.3, 1.7), b = rnd(.3, 1.7); if (rnd() < .45 && !zoo.soil[i] && !zoo.thingAt(p, x, z)) o.tuft(WEST + x * TILE + a, NORTH + z * TILE + b, p.land === 'savanna' ? .42 : .3, c); } }
  return g;
}
/** Grass on tiles that hold nothing. */
function grassMesh(zoo) { const g = new Mesh(), o = garden(g), c = rgb({ grass: '#86b54c', desert: '#b7a45c', jungle: '#5a9c3a', snow: '#b9c9b4' }[zoo.terrain]), much = { grass: .6, desert: .15, jungle: .6, snow: .08 }[zoo.terrain]; seed = 11; for (let z = 0; z < ROWS; z++) for (let x = 0; x < COLS; x++) { const a = rnd(.2, 1.8), b = rnd(.2, 1.8); if (rnd() < much && zoo.inside(x, z) && !zoo.hasPath(x, z) && !zoo.wild[z * COLS + x] && !zoo.built[z * COLS + x] && !zoo.penAt(x, z)) o.tuft(WEST + x * TILE + a, NORTH + z * TILE + b, .3, c); } return g; }
/** Trees around the land, the outer fence and the gate. */
function edgeMesh(zoo) {
  seed = 5; const g = new Mesh(), o = garden(g), box = boxOf(zoo.area), [a, b, c, d] = box.map((v, i) => i < 2 ? v - .3 : v + .3), gx = WEST + GATE[0] * TILE + 1, wild = { grass: ['oak', 'fig'], desert: ['acacia', 'rock', 'thorn'], jungle: ['palm', 'fig', 'fig'], snow: ['pine', 'pine', 'rock'] }[zoo.terrain];
  for (const f of [[a, b, c, b], [c, b, c, d], [c, d, gx + 3, d], [gx - 3, d, a, d], [a, d, a, b]]) o.wood(...f);
  for (const s of [-1, 1]) { g.box(gx + s * 2.6, 0, d, .8, 3.1, .8, rgb('#b98a56')); g.box(gx + s * 2.6, 3.1, d, 1.1, .25, 1.1, rgb('#8f3f2f')); } g.box(gx, 2.5, d, 5, .65, .3, rgb('#2f7a4a')); g.box(gx, 2.62, d, 4.4, .4, .36, rgb('#f5d36a'));
  for (let i = 0, n = 0; i < 400 && n < 60; i++) { const x = rnd(LAND[0] + 1.5, LAND[2] - 1.5), z = rnd(LAND[1] + 1.5, LAND[3] - 1.5), gap = Math.max(a - x, x - c, b - z, z - d), t = zoo.wild[Math.floor((z - NORTH) / TILE) * COLS + Math.floor((x - WEST) / TILE)]; if (gap < 1.6 || gap > 9 || t || Math.abs(x - gx) < 5 && z > d) continue; n++; stamp(g, model(wild[n % wild.length], n % 2), x, z); }
  return g;
}
/** What is built for visitors, standing at the origin with its front to the east. */
const EXTRA = {
  bench(g) { for (let i = 0; i < 3; i++) g.box(-.12 + i * .17, .45, 0, .14, .05, 1.6, shade(rgb('#b07a45'), .92 + i * .06)); for (let i = 0; i < 2; i++) g.box(-.26, .62 + i * .19, 0, .05, .14, 1.6, rgb('#b07a45')); for (const z of [-.65, .65]) { g.box(.18, 0, z, .07, .45, .07, rgb('#2f3438')); g.box(-.26, 0, z, .07, .95, .07, rgb('#2f3438')); g.box(-.04, .4, z, .45, .05, .07, rgb('#2f3438')); } },
  lamp(g) { const c = rgb('#27433a'); g.limb([.6, 0, 0], [.6, .3, 0], .16, .1, c, 8); g.limb([.6, .3, 0], [.6, 2.9, 0], .055, .045, c, 7); g.box(.6, 2.9, 0, .3, .05, .3, c); g.box(.6, 2.95, 0, .24, .36, .24, rgb('#ffe9a3')); g.limb([.6, 3.31, 0], [.6, 3.52, 0], .24, .03, c, 8); g.limb([.6, 2.45, -.4], [.6, 2.45, .4], .025, .025, c, 5); for (const z of [-.4, .4]) { g.ball([.6, 2.3, z], [.17, .14, .17], rgb('#5a9c3a'), 0, 6); for (let i = 0; i < 6; i++) g.ball([.6 + Math.cos(i) * .15, 2.36, z + Math.sin(i) * .15], .05, rgb(i % 2 ? '#e5487a' : '#f7e6ee'), 0, 4); } },
  flowers(g) { for (const [x, z, w, d] of [[0, -.8, 1.75, .15], [0, .8, 1.75, .15], [-.8, 0, .15, 1.45], [.8, 0, .15, 1.45]]) g.box(x, 0, z, w, .22, d, rgb('#cbb893')); g.box(0, 0, 0, 1.5, .15, 1.5, rgb('#5f4128')); g.ball([0, .42, 0], [.36, .4, .36], rgb('#4c8a35'), 0, 8); const hue = ['#e8443a', '#f7c531', '#f4f1ff', '#c04fb8']; for (let i = 0; i < 40; i++) { const x = -.62 + (i % 7) * .207, z = -.62 + (i / 7 | 0) * .24, h = .3 + rnd(.12); if (Math.hypot(x, z) < .34) continue; g.limb([x, .14, z], [x, h, z], .06, .03, rgb('#5f9e3c'), 4); g.ball([x, h + .03, z], [.095, .07, .095], rgb(hue[Math.min(3, Math.hypot(x, z) * 4.6 - 1.2 | 0)]), 0, 5); } },
  shop(g, wall, a, b) {
    g.box(-.35, 0, 0, 2.6, .12, 3.5, rgb('#a89a86')); g.box(-1.5, .12, 0, .14, 2.4, 3.3, rgb(wall)); for (const z of [-1.58, 1.58]) g.box(-.35, .12, z, 2.4, 2.4, .14, rgb(wall)); g.box(.78, .12, 0, .14, .95, 3.3, shade(rgb(wall), .92)); g.box(.8, 1.07, 0, .5, .08, 3.4, rgb('#7a5636')); for (const z of [-1.5, 1.5]) g.box(.78, 1.1, z, .14, 1.42, .18, rgb(wall));
    g.box(-.35, .13, 0, 2.3, .02, 3.1, rgb('#4b3a2e')); g.box(-1.38, 1.1, 0, .16, .08, 2.9, rgb('#7a5636')); g.box(-.4, 2.52, 0, 2.7, .14, 3.6, shade(rgb(a), .8));
    for (let i = 0; i < 8; i++) { const z = -1.8 + i * .45, c = rgb(i % 2 ? b : a); g.quad([.7, 2.66, z], [.7, 2.66, z + .45], [1.72, 2.12, z + .45], [1.72, 2.12, z], c, [.4, .9, 0]); g.quad([1.72, 2.12, z], [1.72, 2.12, z + .45], [1.72, 1.92, z + .45], [1.72, 1.92, z], shade(c, .92), [1, 0, 0]); }
  },
  food(g) { EXTRA.shop(g, '#f3e3c3', '#d8443a', '#fff6e8'); for (let i = 0; i < 6; i++) g.limb([.85, 1.15, -1.2 + i * .28], [.85, 1.33, -1.2 + i * .28], .06, .08, rgb(i % 2 ? '#d8443a' : '#f7c531'), 6); g.limb([-.4, 2.66, 0], [-.4, 3.75, 0], .05, .42, rgb('#d9a050'), 10); g.ball([-.4, 3.95, 0], .46, rgb('#f6b7c8'), 0, 10); g.ball([-.4, 4.4, 0], .36, rgb('#fff3dc'), 0, 9); g.ball([-.4, 4.78, 0], .1, rgb('#c8202c'), 0, 6); },
  gift(g) { EXTRA.shop(g, '#dbe8ef', '#2f7fb5', '#ffffff'); for (let i = 0; i < 5; i++) { const z = -1.2 + i * .42, c = rgb(['#9a6a3c', '#e8a23a', '#77736d'][i % 3]); g.ball([.85, 1.27, z], [.1, .13, .1], c, 0, 6); g.ball([.87, 1.46, z], .085, c, 0, 6); } g.box(-.4, 2.66, 0, .95, .85, .95, rgb('#e5487a')); g.box(-.4, 2.67, 0, .97, .86, .2, rgb('#fbe28a')); g.box(-.4, 2.67, 0, .2, .86, .97, rgb('#fbe28a')); for (const s of [-1, 1]) g.ball([-.4, 3.62, s * .2], [.09, .13, .22], rgb('#fbe28a'), 0, 7); },
};
const extraModel = type => { const key = 'x' + type; if (!made.has(key)) { const keep = seed; seed = 31; const g = new Mesh(); EXTRA[type](g); made.set(key, g); seed = keep; } return made.get(key); };
const middleOf = e => { const s = EXTRAS[e.type].size || 1; return [WEST + (e.x + s / 2) * TILE, NORTH + (e.z + s / 2) * TILE]; };
function extrasMesh(zoo) { const g = new Mesh(); for (const e of zoo.extras) stamp(g, extraModel(e.type), ...middleOf(e), SIDES[e.side]); return g; }
/** Small things that move or come and go. */
const BITS = {
  balloon() { const g = new Mesh(); g.limb([.1, .9, .25], [0, 2, .3], .012, .012, rgb('#f4f1e6'), 4); g.ball([0, 2.2, .3], [.19, .24, .19], rgb('#e8443a'), 0, 8); return g; },
  ball() { const g = new Mesh(); g.ball([0, 0, 0], .24, n => (Math.atan2(n[2], n[0]) / PI * 3 + 6) % 2 < 1 ? rgb('#d8452f') : rgb('#f6efe0'), 0, 14); return g; },
  tyre() { const g = new Mesh(); g.limb([0, 0, 0], [0, -.95, 0], .025, .025, rgb('#d9c08a'), 5); for (let i = 0; i < 12; i++) { const p = q => [Math.cos(q / 12 * 2 * PI) * .3, -1.25 + Math.sin(q / 12 * 2 * PI) * .3, 0]; g.limb(p(i), p(i + 1), .1, .1, rgb('#2a2a2e'), 6); } return g; },
  dung() { const g = new Mesh(); for (const [x, y, z, r] of [[0, .05, 0, .13], [.1, .04, .08, .1], [-.08, .04, .09, .09], [.01, .13, .03, .08]]) g.ball([x, y, z], [r, r * .7, r], rgb('#5a4025'), 0, 6); return g; },
  litter() { const g = new Mesh(); g.limb([-.3, .05, .1], [-.12, .05, .2], .05, .05, rgb('#d9483b'), 6); g.quad([.1, .03, -.2], [.35, .03, -.1], [.28, .05, .12], [.02, .04, .02], rgb('#f4f1e6'), [0, 1, 0]); g.quad([-.1, .03, -.35], [.05, .04, -.3], [0, .04, -.15], [-.15, .03, -.2], rgb('#e6c14a'), [0, 1, 0]); return g; },
};

/* ===== visitors: bones are 0 body, 1 and 2 legs, 3 and 4 arms ===== */
const LOOKS = [['#d94f45', '#38465e', '#4a2f1c', '#e8b48c'], ['#3f7fc4', '#c9b48c', '#1f1a18', '#8d5a3a'], ['#f0b93a', '#4b5a3c', '#8a4b22', '#f0c8a4'], ['#5aa866', '#5b4a7a', '#d9b56a', '#e8b48c'], ['#e98bb0', '#e9e4da', '#2b1d16', '#c08a5e'], ['#f4f1ea', '#a8453a', '#77736d', '#f0c8a4']];
function person([shirt, legs, hair, skin, hat]) {
  const g = new Mesh(), S = rgb(skin), T = rgb(shirt), part = (bone, make) => { const n = g.b.length; make(); for (let i = n; i < g.b.length; i += 8) g.b[i] = bone; };
  for (const s of [-1, 1]) { part(s < 0 ? 1 : 2, () => { g.limb([0, .84, s * .09], [0, .08, s * .1], .1, .065, rgb(legs)); g.ball([.05, .05, s * .1], [.13, .06, .065], rgb('#3a2c24'), 0, 6); }); part(s < 0 ? 3 : 4, () => { g.limb([0, 1.33, s * .21], [.02, 1.02, s * .25], .062, .05, T); g.limb([.02, 1.02, s * .25], [.06, .78, s * .24], .045, .04, S); }); }
  part(0, () => { g.ball([0, 1.1, 0], [.14, .32, .2], T, 0, 8); g.limb([0, 1.36, 0], [0, 1.48, 0], .06, .06, S); g.ball([.01, 1.58, 0], [.12, .145, .12], S, 0, 8); g.ball([-.025, 1.63, 0], [.13, .13, .135], rgb(hair), 0, 8); if (hat) { g.limb([0, 1.66, 0], [0, 1.69, 0], .25, .24, rgb(hat), 10); g.ball([0, 1.7, 0], [.135, .12, .135], rgb(hat), 0, 8); } });
  return g;
}
const UNIFORM = { keeper: ['#7d8a4e', '#5d5638', '#4a2f1c', '#e8b48c', '#b79a5b'], cleaner: ['#ef8a2e', '#3a4a66', '#1f1a18', '#8d5a3a', '#ef8a2e'], vet: ['#f4f6f8', '#2f8f8a', '#2a1c14', '#c98f66', '#2f8f8a'] };
/** Bones of a walking visitor; `go` is 0 when standing. */
const limbs = (out, ...bend) => { out.set(ONE); bend.forEach((a, i) => out.set(turn([0, i < 2 ? .84 : 1.33, 0], [0, 0, a]), 16 * i + 16)); return out; };
const stride = (out, phase, go) => { const s = Math.sin(phase) * .55 * go; return limbs(out, s, -s, -s * .8, s * .8); };
const sitting = out => limbs(out, 1.05, 1.05, .55, .55);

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
precision highp float; in vec2 uv, xz; uniform sampler2D tex; uniform float t, grid; uniform vec4 wet[16], box, tint; uniform vec4 area; out vec4 o;
void main(){ vec4 c = texture(tex,uv); if(c.a<.75){ float w = sin(xz.x*1.1+xz.y*3.4+sin(xz.x*.9-t*.5)*1.7+t*.6)*sin(xz.y*.8-xz.x*.6+sin(xz.y*1.3+t*.35)*1.5); c.rgb += smoothstep(.8,1.,w)*.16 + w*.035;
 for(int i=0;i<16;i++) if(wet[i].w>0.){ vec2 q = xz-wet[i].xy; float c1=cos(wet[i].z), s1=sin(wet[i].z), L=wet[i].w; q = vec2(c1*q.x-s1*q.y, s1*q.x+c1*q.y)/vec2(L,L*.5); // ripples around a swimmer
  float d = length(q); c.rgb += .3*smoothstep(1.9,.9,d)*smoothstep(.55,.95,sin(d*9.-t*4.+sin(q.x*5.)*.5)); } }
 if(grid>0. && xz.x>area.x && xz.y>area.y && xz.x<area.z && xz.y<area.w){ vec2 g = abs(fract((xz-area.xy)/2.+.5)-.5)*2.; c.rgb = mix(c.rgb, vec3(1.), .38*step(min(g.x,g.y),grid)); } // tile lines while building
 if(xz.x>box.x && xz.x<box.z && xz.y>box.y && xz.y<box.w){ vec2 e = min(xz-box.xy, box.zw-xz); c.rgb = mix(c.rgb, tint.rgb, min(e.x,e.y)<.16 ? .95 : tint.a); }
 o = vec4(c.rgb,1.); }`;
