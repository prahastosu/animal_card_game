/* The zoo around the animals: ground, plants, fences, visitors, food, and the graphics card. */
'use strict';
const LAND = [-52, -41, 52, 41], TEX = 16; // metres; texture pixels per metre
const PAL = (o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, v.map(rgb)])))({ grass: ['#5f8f3a', '#7fae4a', '#94bd58'], desert: ['#cfae72', '#dcc088', '#e8d3a2'], dry: ['#b8a052', '#cdb868', '#dccb84'], dirt: ['#a97e50', '#bb9162', '#c8a374'], jungle: ['#3f7432', '#55903d', '#6da84a'], snow: ['#d3e2ee', '#e9f2f8', '#ffffff'], stone: ['#c9b48c', '#d9c6a0', '#e5d6b5'], planks: ['#8f6a42', '#a57c50', '#b98f60'], sand: ['#dcc387', '#e6d19a', '#f0deb0'], mud: ['#5b3f28', '#6d4d32', '#7d5b3d'], mortar: ['#a89168'], water: ['#3f9fc4', '#1f6fa0', '#3f8f8a', '#23605f'], shore: ['#8a7145', '#bfe3f2'] });
/** Paint part of the ground (in metres) as texture pixels. Alpha 128 marks water, 0 the hole of a tank. */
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
        const w1 = (noise(x * 1.3, z * 1.3, 8) - .5) * .9, w2 = (noise(x * 1.3 + 40, z * 1.3, 8) - .5) * .9, s = soil(Math.floor((x + w1 - WEST) / TILE), Math.floor((z + w2 - NORTH) / TILE)); if (s > 1 && s !== TANK && pen) c = three(s === 2 ? PAL.sand : PAL.mud);
        const u = (x - WEST) / TILE - .5, v = (z - NORTH) / TILE - .5, X = Math.floor(u), Z = Math.floor(v), f = u - X, g = v - Z, d = (wet(X, Z) * (1 - f) + wet(X + 1, Z) * f) * (1 - g) + (wet(X, Z + 1) * (1 - f) + wet(X + 1, Z + 1) * f) * g + (noise(x * 1.1, z * 1.1, 8) - .5) * .2, k = land === 'jungle' || land === 'forest' ? 2 : 0;
        if (d > .47) { c = blend(PAL.water[k], PAL.water[k + 1], smooth(.5, 1, d)); a = 128; } else if (d > .36) c = blend(c, PAL.shore[icy ? 1 : 0], smooth(.36, .46, d));
      }
    }
    if (pen && soil(tx, tz) === TANK) a = 0;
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
  return { g, bush, pine, log, shelter, frame, swing, scratch, ice, frond, acacia, tree, palm, fern, tuft, rock, wood, wire, wall, bamboo };
}
/** One of everything that can be placed, standing at the origin. Two versions of each, made once. */
const MAKE = {
  coral: (o, v) => { const hue = ['#e8705f', '#f2a63c', '#c76bb0', '#f4d9c0']; o.g.ball([0, .2, 0], [.6, .4, .55], rgb('#8d8577'), 0, 7); o.g.ball([.35, .12, .3], [.35, .28, .32], rgb('#a0978a'), 0, 6); for (let i = 0; i < 9; i++) { const a = i * 2.4 + v, r = .12 + i * .045, x = Math.cos(a) * r, z = Math.sin(a) * r, c = rgb(hue[(i + v) % 4]); for (let k = 0; k < 3; k++) o.g.limb([x, .35, z], [x + rnd(-.22, .22), rnd(.65, 1.05), z + rnd(-.22, .22)], .06, .035, c, 5); } },
  weed: o => { for (let i = 0; i < 11; i++) { let p = [rnd(-.6, .6), 0, rnd(-.6, .6)]; const h = rnd(.9, 1.9), c = shade(rgb(i % 2 ? '#4f8f3a' : '#7a9a35'), rnd(.85, 1.1)), a = rnd(6); for (let k = 1; k < 5; k++) { const q = [p[0] + .1 * Math.sin(k * 1.7 + a), h * k / 4, p[2] + .1 * Math.cos(k * 1.7 + a)]; o.g.limb(p, q, .06, k === 4 ? .015 : .055, c, 4); p = q; } } },
  hoop: o => { for (let i = 0; i < 16; i++) { const p = q => [Math.cos(q / 8 * PI) * .75, 1.35 + Math.sin(q / 8 * PI) * .75, 0]; o.g.limb(p(i), p(i + 1), .06, .06, rgb(i % 4 < 2 ? '#e8443a' : '#ffffff'), 6); } for (const s of [-1, 1]) { o.g.limb([s * .75, 1.35, 0], [s * .75, 0, 0], .035, .035, rgb('#dfe7ec'), 5); o.g.ball([s * .75, .03, 0], [.24, .13, .24], rgb('#f7c531'), 0, 7); } },
  bubbles: o => { o.g.ball([0, .1, 0], [.4, .25, .4], rgb('#9aa3a8'), 0, 7); for (let i = 0; i < 26; i++) { const y = .3 + i * .1, r = .05 + i * .008; o.g.ball([Math.sin(i * 2.4) * r * 1.8, y, Math.cos(i * 2.4) * r * 1.8], .035 + (i % 3) * .018, rgb('#e6f8ff'), 0, 5); } },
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
const DEEP = rgb('#1f7fa3');
/** The sides of a pen's tank, tile by tile: [x, z of the tile, a, b towards the outside], in metres from the middle of the tile. */
const tankSides = (zoo, p) => { const wet = (x, z) => x >= p.x0 && z >= p.z0 && x <= p.x1 && z <= p.z1 && zoo.soil[z * COLS + x] === TANK, l = []; for (const [x, z] of zoo.tiles(p)) if (wet(x, z)) for (const [a, b] of SIDES) if (!wet(x + a, z + b)) l.push([x, z, a, b]); return l; };
/** Floor, walls, posts and ramp of a tank. */
function basin(zoo, p, g) {
  const LEVEL = zoo.levelOf(p), FLOOR = LEVEL - DEPTH, RIM = LEVEL + .18, green = c => blend(c, rgb('#5f7a2c'), zoo.murk(p) * .33), floor = green(blend(rgb('#e9d9a6'), DEEP, .5)), ramp = zoo.rampOf(p), steel = rgb('#dfe7ec'), stone = rgb('#b9b2a4');
  for (const [x, z, i] of zoo.tiles(p)) if (zoo.soil[i] === TANK) { const [cx, cz] = middle(x, z), c = shade(floor, .94 + .1 * hash(x, z, 7)); g.quad([cx - 1, FLOOR, cz - 1], [cx - 1, FLOOR, cz + 1], [cx + 1, FLOOR, cz + 1], [cx + 1, FLOOR, cz - 1], c, [0, 1, 0]); }
  for (const [x, z, a, b] of tankSides(zoo, p)) {
    const [cx, cz] = middle(x, z), at = (s, y, o = 1) => [cx + a * o - b * s, y, cz + b * o + a * s], wall = green(blend(rgb('#cfe6ea'), DEEP, .55)); g.quad(at(-1, FLOOR), at(1, FLOOR), at(1, 0), at(-1, 0), wall, [-a, .4, -b]);
    g.box(cx + a * .93, 0, cz + b * .93, a ? .14 : 2, .16, b ? .14 : 2, stone); // the stone foot under the glass
    if (!LEVEL) continue;
    const open = ramp && x === ramp.tile[0] + ramp.dir[0] && z === ramp.tile[1] + ramp.dir[1] && a === -ramp.dir[0] && b === -ramp.dir[1]; if (!open) g.box(cx + a * .95, RIM - .07, cz + b * .95, a ? .1 : 2, .08, b ? .1 : 2, steel);
    for (const s of [-1, 1]) g.box(cx + a * .95 - b * s * .96, .16, cz + b * .95 + a * s * .96, .08, RIM - .2, .08, steel);
  }
  if (ramp && !LEVEL) { // a beach that slopes down into the water
    const [x, z] = ramp.top, [a, b] = ramp.dir, at = (u, s, y) => [x + a * u - b * s, y, z + b * u + a * s], c = rgb('#e6d19a'); g.quad(at(-1.1, -.9, .03), at(-1.1, .9, .03), at(.05, .95, .03), at(.05, -.95, .03), c, [0, 1, 0]); g.quad(at(0, -.95, .18), at(0, .95, .18), at(.25, .95, .02), at(.25, -.95, .02), c, [0, 1, 0]); g.quad(at(.2, -.95, .02), at(.2, .95, .02), at(1.9, .8, -1.1), at(1.9, -.8, -1.1), shade(c, .95), [a * .5, .85, b * .5]);
  } else if (ramp) {
    const [x, z] = ramp.foot, [a, b] = ramp.dir, at = (u, s, y) => [x + a * u - b * s, y, z + b * u + a * s], c = rgb('#c9b48c');
    for (let i = 0; i < 6; i++) { const u = i / 3, v = (i + 1) / 3, h = LEVEL * i / 6, k = LEVEL * (i + 1) / 6; g.quad(at(u, -.8, h), at(u, .8, h), at(v, .8, k), at(v, -.8, k), shade(c, i % 2 ? .93 : 1.04), norm([-a * .6, 1, -b * .6])); for (const s of [-.8, .8]) g.quad(at(u, s, 0), at(v, s, 0), at(v, s, k), at(u, s, h), shade(stone, .85), [-b * Math.sign(s), .2, a * Math.sign(s)]); }
  }
}
/** The water of a tank and its glass, drawn see-through over everything else: [mesh] or nothing. */
function waterMesh(zoo, p) {
  const LEVEL = zoo.levelOf(p), RIM = LEVEL + .18, g = new Mesh(), c = blend(p.animals.some(a => KINDS[a.kind].land === 'fresh') ? rgb('#4a9a86') : rgb('#3aa3cf'), rgb('#6f8a2c'), zoo.murk(p) * .45);
  if (LEVEL) for (const [x, z, a, b] of tankSides(zoo, p)) { const [cx, cz] = middle(x, z), at = (s, y) => [cx + a * .97 - b * s, y, cz + b * .97 + a * s]; g.quad(at(-1, 0), at(1, 0), at(1, LEVEL), at(-1, LEVEL), c, [a, 0, b]); g.quad(at(-1, LEVEL), at(1, LEVEL), at(1, RIM), at(-1, RIM), [1, 1, 1], [a, 0, b]); }
  for (const [x, z, i] of zoo.tiles(p)) if (zoo.soil[i] === TANK) { const [cx, cz] = middle(x, z); g.quad([cx - 1, LEVEL, cz - 1], [cx - 1, LEVEL, cz + 1], [cx + 1, LEVEL, cz + 1], [cx + 1, LEVEL, cz - 1], c, [0, 1, 0]); }
  return g.i.length ? g : null;
}
/** Fence, gate and everything placed in one pen. The same pen always looks the same. */
function penMesh(zoo, p) {
  seed = 7 + p.x0 * 311 + p.z0 * 9973; const g = new Mesh(), o = garden(g), e = .1, [x0, z0, x1, z1] = boxOf(p).map((v, i) => i < 2 ? v + e : v - e), high = p.land !== 'snow' && wired(p), rail = p.land === 'snow' ? o.wall : high ? o.wire : o.wood;
  // the glass of a tank is the fence where it stands at the edge
  const W = p.x1 - p.x0 + 1, H = p.z1 - p.z0 + 1, LEVEL = zoo.levelOf(p), wet = (x, z) => LEVEL > 0 && zoo.soil[z * COLS + x] === TANK, along = (n, isWet, line) => { for (let i = 0; i < n;) { let j = i; while (j < n && isWet(j) === isWet(i)) j++; if (!isWet(i)) line(i ? i * TILE - e : 0, j < n ? j * TILE - e : n * TILE - 2 * e); i = j; } };
  along(W, i => wet(p.x0 + i, p.z0), (a, b) => rail(x0 + a, z0, x0 + b, z0)); along(H, i => wet(p.x1, p.z0 + i), (a, b) => rail(x1, z0 + a, x1, z0 + b)); along(W, i => wet(p.x0 + i, p.z1), (a, b) => rail(x0 + b, z1, x0 + a, z1)); along(H, i => wet(p.x0, p.z0 + i), (a, b) => rail(x0, z0 + b, x0, z0 + a));
  basin(zoo, p, g);
  if (p.door && zoo.soil[p.door[2] * COLS + p.door[1]] !== TANK) { const [i, x, z] = p.door, [a, b] = middle(i % COLS, i / COLS | 0), [c, d] = middle(x, z), mx = (a + c) / 2, mz = (b + d) / 2, side = b === d, h = high ? 2.3 : 1.4, col = rgb('#7f3d2b'); g.box(mx, .06, mz, side ? .26 : 1.3, h, side ? 1.3 : .26, col); g.box(mx, h * .45, mz, side ? .34 : 1.1, .12, side ? 1.1 : .34, rgb('#e0b45a')); } // the keeper's gate
  if (p.pump) { // the filter: a pump in the water, its lamp above it: green, yellow or red
    const [x, z] = p.pump, foot = LEVEL - DEPTH, c = rgb('#8b98a5'), lamp = rgb(['#46c25a', '#f7c531', '#e8443a'][zoo.murk(p)]); g.box(x, foot, z, .5, DEPTH + .3, .5, c); g.box(x, LEVEL + .3, z, .58, .08, .58, shade(c, .7)); g.limb([x, LEVEL + .38, z], [x, LEVEL + .6, z], .13, .11, lamp, 8); for (let i = 0; i < 4; i++) g.box(x, foot + .4 + i * .22, z, .56, .08, .56, shade(c, .5));
  }
  if (zoo.wetDoor(p)) { // steps over the glass, a deck and a gate, for a keeper who dives
    const [i, x, z] = p.door, [a, b] = middle(i % COLS, i / COLS | 0), [c, d] = middle(x, z), u = (c - a) / TILE, v = (d - b) / TILE, top = LEVEL + DECK, red = rgb('#7f3d2b'), gold = rgb('#e0b45a'), plank = rgb('#c9b48c'), steel = rgb('#dfe7ec');
    const put = (o, s, y, w, h, l, col) => g.box((a + c) / 2 + u * o - v * s, y, (b + d) / 2 + v * o + u * s, u ? w : l, h, u ? l : w, col);
    for (let k = 0; k < 5; k++) put(-.45 + k * .1, 0, 0, .1, top * (k + 1) / 5, 1.1, shade(plank, k % 2 ? .85 : 1)); put(.5, 0, top - .1, 1, .1, 1.4, plank);
    for (const s of [-.62, .62]) { put(0, s, 0, .14, top + 1.25, .14, red); put(.95, s, top, .06, .8, .06, steel); put(.5, s, top + .74, .95, .06, .06, steel); } put(0, 0, top + 1.1, .16, .3, 1.38, red); put(0, 0, top + 1.2, .2, .1, 1.1, gold);
  }
  for (const t of p.things) if (t.type !== 'ball') { const n = g.n; stamp(g, model(t.type, hash(t.x, t.z, 4) > .5 ? 1 : 0), ...centre(t)); const up = t.type === 'hoop' ? LEVEL + .001 : THINGS[t.type].tank ? LEVEL - DEPTH : 0; if (up) for (let i = n; i < g.n; i++) { g.v[i * 9 + 1] += up; if (up < 0) for (let k = 0; k < 3; k++) g.v[i * 9 + 6 + k] = mix(g.v[i * 9 + 6 + k], DEEP[k], .4); } }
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
  bin(g) { g.limb([.5, 0, 0], [.5, .78, 0], .2, .24, rgb('#2f7a4a'), 10); g.limb([.5, .78, 0], [.5, .84, 0], .27, .25, rgb('#1f5a35'), 10); g.ball([.5, .86, 0], [.23, .13, .23], rgb('#2f7a4a'), 0, 8); g.box(.72, .56, 0, .06, .12, .24, rgb('#14251b')); },
  burger(g) { EXTRA.shop(g, '#f0d9a8', '#e8a21f', '#7a2f20'); for (let i = 0; i < 4; i++) g.limb([.85, 1.15, -1.1 + i * .4], [.85, 1.22, -1.1 + i * .4], .1, .1, rgb('#a5522a'), 7); const b = [-.4, 2.7, 0]; g.ball(add(b, [0, .15, 0]), [.75, .22, .75], rgb('#d9973f'), 0, 12); g.limb(add(b, [0, .28, 0]), add(b, [0, .4, 0]), .8, .8, rgb('#6bab3a'), 12); g.limb(add(b, [0, .4, 0]), add(b, [0, .6, 0]), .74, .74, rgb('#6d3a20'), 12); g.limb(add(b, [0, .6, 0]), add(b, [0, .68, 0]), .8, .8, rgb('#f7c531'), 12); g.ball(add(b, [0, .7, 0]), [.77, .5, .77], n => n[1] > .5 && hash(n[0] * 9 | 0, n[2] * 9 | 0, 3) > .7 ? rgb('#fff1c9') : rgb('#dd9a42'), 0, 14); },
  /** A small stall on wheels under a striped roof; what it sells stands on top. */
  cart(g, wall, a, b) { g.box(-.1, .35, 0, .9, .75, 1.3, rgb(wall)); g.box(.38, .5, 0, .04, .4, 1.1, shade(rgb(a), .95)); g.box(-.05, 1.1, 0, 1.1, .07, 1.45, rgb('#7a5636')); for (const z of [-.68, .68]) { g.limb([.05, .3, z - .04], [.05, .3, z + .04], .3, .3, rgb('#3a2c24'), 10); g.limb([-.45, 1.1, z * .95], [-.45, 2.2, z * .95], .035, .035, rgb('#e9e4da'), 5); g.limb([.45, 1.1, z * .95], [.45, 2.2, z * .95], .035, .035, rgb('#e9e4da'), 5); } for (let i = 0; i < 6; i++) { const z = -.87 + i * .29, c = rgb(i % 2 ? b : a); g.quad([0, 2.55, z], [0, 2.55, z + .29], [.75, 2.15, z + .29], [.75, 2.15, z], c, [.5, .85, 0]); g.quad([-.75, 2.15, z], [-.75, 2.15, z + .29], [0, 2.55, z + .29], [0, 2.55, z], shade(c, .92), [-.5, .85, 0]); } },
  drinks(g) { EXTRA.cart(g, '#dff0f5', '#2f9fc4', '#ffffff'); for (let i = 0; i < 4; i++) g.limb([.2, 1.17, -.5 + i * .3], [.2, 1.4, -.5 + i * .3], .055, .07, rgb(['#f08a2e', '#d8443a', '#6bab3a', '#f7c531'][i]), 7); g.limb([0, 2.5, 0], [0, 3.05, 0], .16, .24, rgb('#f08a2e'), 10); g.limb([.05, 3, 0], [.15, 3.4, 0], .025, .025, rgb('#ffffff'), 5); },
  popcorn(g) { EXTRA.cart(g, '#c8202c', '#c8202c', '#fff6e8'); g.box(-.05, 1.17, 0, .7, .6, .9, rgb('#f7e3a0')); for (let i = 0; i < 26; i++) g.ball([-.05 + rnd(-.3, .3), 1.78 + rnd(.08), rnd(-.4, .4)], .07, rgb(i % 3 ? '#fff6dc' : '#f4d77a'), 0, 5); },
  balloons(g) { EXTRA.cart(g, '#f4e7ff', '#8a5bc4', '#ffffff'); const hue = ['#e8443a', '#f7c531', '#2f9fc4', '#6bab3a', '#e5487a']; for (let i = 0; i < 9; i++) { const a = i * 2.4, r = .18 + i * .055, p = [Math.cos(a) * r, 3.05 + (i % 3) * .28, Math.sin(a) * r]; g.limb([0, 2.5, 0], p, .01, .01, rgb('#f4f1e6'), 4); g.ball(p, [.2, .25, .2], rgb(hue[i % 5]), 0, 8); } },
  photo(g) { g.box(-.55, 0, 0, .12, 2.1, 1.75, rgb('#8d6a45')); g.box(-.48, .12, 0, .03, 1.85, 1.6, rgb('#8fd0ee')); g.ball([-.45, .5, -.3], [.04, .45, .6], rgb('#6bab3a'), 0, 9); g.ball([-.44, .4, .4], [.04, .35, .5], rgb('#4c8a35'), 0, 9); g.ball([-.4, 1.05, .2], [.06, .34, .32], rgb('#e8a23a'), 0, 10); for (const z of [-.05, .45]) g.ball([-.4, 1.36, z], [.05, .1, .1], rgb('#c47a22'), 0, 7); for (const z of [.1, .3]) g.ball([-.34, 1.12, z], .035, rgb('#1b1818'), 0, 5); g.box(.6, 0, -.6, .06, 1.25, .06, rgb('#2f3438')); g.box(.6, 1.25, -.6, .22, .2, .3, rgb('#2f3438')); g.limb([.5, 1.35, -.6], [.38, 1.35, -.6], .07, .08, rgb('#77808a'), 8); },
  play(g) { const w = rgb('#b07a45'), red = rgb('#d8443a'), yellow = rgb('#f7c531'); g.box(0, 0, 0, 3.7, .05, 3.7, rgb('#dcc387')); for (const [x, z] of [[-1.5, -1.5], [-.3, -1.5], [-1.5, -.3], [-.3, -.3]]) g.limb([x, 0, z], [x, 2.3, z], .07, .07, w, 6); g.box(-.9, 1.2, -.9, 1.3, .08, 1.3, w); g.limb([-.9, 2.3, -.9], [-.9, 3.05, -.9], 1.1, .03, red, 4); for (const s of [-1, 1]) g.quad([-.25, 1.25, -.9 + s * .32], [1.5, .15, -.9 + s * .32], [1.5, .35, -.9 + s * .32], [-.25, 1.5, -.9 + s * .32], yellow, [0, .3, s]); g.quad([-.25, 1.27, -1.22], [-.25, 1.27, -.58], [1.5, .17, -.58], [1.5, .17, -1.22], yellow, [.5, .85, 0]);
    for (const z of [.3, 1.6]) { g.limb([-1.2, 0, z - .3], [-1.2, 1.9, z], .05, .05, rgb('#2f7fb5'), 6); } g.limb([-1.2, 1.9, .3], [-1.2, 1.9, 1.6], .05, .05, rgb('#2f7fb5'), 6); for (const z of [.65, 1.25]) { for (const s of [-.14, .14]) g.limb([-1.2, 1.9, z + s], [-1.1, .5, z + s], .015, .015, rgb('#4b5a6b'), 4); g.box(-1.1, .46, z, .24, .05, .36, red); } g.limb([.4, .45, 1.1], [1.6, .3, 1.1], .06, .06, rgb('#6bab3a'), 6); g.limb([1, 0, 1.1], [1, .38, 1.1], .13, .05, w, 6); },
  carousel(g) { g.limb([0, 0, 0], [0, .3, 0], 2.75, 2.75, rgb('#c9a36a'), 20); g.limb([0, .3, 0], [0, .31, 0], 2.7, .01, rgb('#e6d3a8'), 20); g.limb([0, .3, 0], [0, 3.1, 0], .45, .4, rgb('#f0e2c0'), 12); },
  wheel(g) { const c = rgb('#d9dee6'); g.box(0, 0, 0, 2.6, .15, 3.6, rgb('#a89a86')); for (const x of [-.75, .75]) for (const z of [-1.6, 1.6]) g.limb([x, .1, z], [x * .75, 3.5, 0], .1, .07, c, 7); g.limb([-.7, 3.5, 0], [.7, 3.5, 0], .16, .16, rgb('#8f3f2f'), 9); g.box(1.1, 0, 1.4, .7, 1.7, .7, rgb('#2f7fb5')); g.box(1.1, 1.7, 1.4, .95, .1, .95, rgb('#ffffff')); },
  hedge(g) { const o = garden(g); g.box(0, 0, 0, 1.75, .6, 1.55, rgb('#2f5f27')); for (const x of [-.55, 0, .55]) o.bush(x, 0, .95, '#3a7030', '#74a945'); },
  shade(g) { garden(g).tree(0, 0, .85); g.box(0, 0, 0, 1.3, .12, 1.3, rgb('#cbb893')); },
  flags(g) { ['#e8443a', '#f7c531', '#2f9fc4'].forEach((c, i) => { const z = -.65 + i * .65, h = 3 + (i % 2) * .5; g.limb([0, 0, z], [0, h, z], .04, .03, rgb('#e9e4da'), 6); for (let k = 0; k < 4; k++) { const a = q => Math.sin(q * 1.8) * .1; g.quad([k * .22, h - .55, z + a(k)], [k * .22 + .22, h - .55, z + a(k + 1)], [k * .22 + .22, h, z + a(k + 1)], [k * .22, h, z + a(k)], shade(rgb(c), k % 2 ? 1 : .88), [0, .3, 1]); } }); },
  statue(g) { g.box(0, 0, 0, 1.5, .25, 1.5, rgb('#a89a86')); g.box(0, .25, 0, 1.15, .75, .85, rgb('#cfc3ab')); const y = 1, c = rgb('#d9a52a'), L = (a, b, r, q) => g.limb([a[0], y + a[1], a[2]], [b[0], y + b[1], b[2]], r, q, c, 9); L([-.35, .18, 0], [.15, .5, 0], .2, .22); L([.15, .45, 0], [.27, .8, 0], .24, .26); g.ball([.3, y + .85, 0], [.3, .33, .32], shade(c, .82), 0, 10); g.ball([.42, y + .9, 0], [.2, .2, .18], c, 0, 9); g.ball([.6, y + .84, 0], [.1, .09, .1], c, 0, 7); for (const z of [-.14, .14]) { L([.27, .4, z], [.36, .03, z], .08, .07); L([-.35, .1, z * 1.5], [-.05, .05, z * 1.6], .12, .07); g.ball([.32, y + 1.13, z], .07, c, 0, 6); } L([-.5, .12, 0], [-.55, .12, .35], .04, .05); },
  fountain(g) { const stone = rgb('#cfc3ab'), wet = rgb('#4fb0d2'); g.limb([0, 0, 0], [0, .5, 0], 1.75, 1.75, stone, 18); g.limb([0, .5, 0], [0, .56, 0], 1.82, 1.82, shade(stone, 1.08), 18); g.limb([0, .56, 0], [0, .575, 0], 1.55, .01, wet, 18); g.limb([0, .5, 0], [0, 1.4, 0], .22, .16, stone, 10); g.limb([0, 1.4, 0], [0, 1.6, 0], .3, .8, stone, 14); g.limb([0, 1.6, 0], [0, 1.62, 0], .7, .01, wet, 14); g.limb([0, 1.6, 0], [0, 2.2, 0], .12, .05, stone, 8); for (let i = 0; i < 10; i++) { const a = i / 10 * 2 * PI; let p = [0, 2.2, 0]; for (let k = 1; k < 5; k++) { const t = k / 4, q = [Math.cos(a) * t * 1.15, 2.2 + 1.5 * t - 3.1 * t * t, Math.sin(a) * t * 1.15]; g.limb(p, q, .035, .03, rgb('#cdeefa'), 4); p = q; } } },
};
/** The moving parts of rides: where seat i of 6 is, as [x, y, z, yaw] from the middle of the ride. */
const seatOf = (type, i, t) => { const a = i / 6 * 2 * PI + t * (type === 'wheel' ? .22 : .5); return type === 'wheel' ? [0, 3.5 + 2.45 * Math.sin(a) - .55, 2.45 * Math.cos(a), 0] : type === 'carousel' ? [2 * Math.cos(a), .75 + .16 * Math.sin(t * 2 + i * 2), -2 * Math.sin(a), a + PI / 2] : [[-.9, 1.25, -.9, 0], [1.2, .1, -.9, 0], [-1.1, .1, .65, 0], [-1.1, .1, 1.25, 0], [1.6, .1, 1.5, 2], [.3, .1, .4, 3]][i]; };
const extraModel = type => { const key = 'x' + type; if (!made.has(key)) { const keep = seed; seed = 31; const g = new Mesh(); EXTRA[type](g); made.set(key, g); seed = keep; } return made.get(key); };
const middleOf = e => { const s = EXTRAS[e.type].size || 1; return [WEST + (e.x + s / 2) * TILE, NORTH + (e.z + s / 2) * TILE]; };
function extrasMesh(zoo) { const g = new Mesh(); for (const e of zoo.extras) stamp(g, extraModel(e.type), ...middleOf(e), SIDES[e.side]); return g; }
/** Small things that move or come and go. */
const BITS = {
  roof() { const g = new Mesh(); for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI, b = (i + 1) / 12 * 2 * PI, p = (q, r, y) => [Math.cos(q) * r, y, Math.sin(q) * r], c = rgb(i % 2 ? '#fff6e8' : '#d8443a'); g.tri([0, 4.1, 0], p(b, 2.85, 3.05), p(a, 2.85, 3.05), c, norm([Math.cos(a), 1.8, Math.sin(a)])); g.quad(p(a, 2.85, 2.75), p(b, 2.85, 2.75), p(b, 2.85, 3.05), p(a, 2.85, 3.05), rgb(i % 2 ? '#f7c531' : '#2f7fb5'), p(a, 1, 0)); } g.ball([0, 4.2, 0], .16, rgb('#f7c531'), 0, 7); return g; },
  horse() { const g = new Mesh(), c = rgb('#fbf7ee'); g.limb([0, -.45, 0], [0, 2, 0], .03, .03, rgb('#f7c531'), 5); g.ball([0, .05, 0], [.42, .19, .15], c, 0, 9); g.limb([.3, .12, 0], [.5, .45, 0], .11, .08, c); g.limb([.48, .47, 0], [.68, .36, 0], .085, .055, c); for (const x of [-.28, .28]) for (const z of [-.08, .08]) g.limb([x, 0, z], [x + (x > 0 ? .16 : -.14), -.35, z], .05, .035, c, 5); g.box(-.02, .18, 0, .3, .08, .32, rgb('#c8202c')); g.limb([-.4, .1, 0], [-.6, -.15, 0], .05, .03, rgb('#d9a52a'), 5); g.limb([.3, .28, 0], [.45, .58, 0], .05, .04, rgb('#d9a52a'), 5); return g; },
  rim() { const g = new Mesh(), c = rgb('#e8443a'), p = (i, x, r = 2.45) => [x, Math.sin(i / 12 * PI) * r, Math.cos(i / 12 * PI) * r]; for (const x of [-.42, .42]) for (let i = 0; i < 24; i++) { g.limb(p(i, x), p(i + 1, x), .055, .055, c, 5); if (i % 4 === 0) g.limb([x, 0, 0], p(i, x), .04, .04, rgb('#f4f1ea'), 5); } for (let i = 0; i < 24; i += 2) g.ball(p(i, .5, 2.45), .07, rgb('#ffe9a3'), 0, 5); return g; },
  cabin() { const g = new Mesh(), c = rgb('#f7c531'); g.limb([-.42, .55, 0], [.42, .55, 0], .03, .03, rgb('#4b5a6b'), 5); for (const s of [-1, 1]) { g.limb([s * .32, .55, 0], [s * .32, -.2, s * .3], .025, .025, rgb('#4b5a6b'), 4); g.box(0, -.35, s * .36, .75, .42, .05, c); g.box(s * .36, -.35, 0, .05, .42, .72, c); } g.box(0, -.4, 0, .75, .06, .75, shade(c, .8)); g.limb([0, .62, 0], [0, .85, 0], .62, .04, rgb('#2f7fb5'), 8); return g; },
  balloon() { const g = new Mesh(); g.limb([.1, .9, .25], [0, 2, .3], .012, .012, rgb('#f4f1e6'), 4); g.ball([0, 2.2, .3], [.19, .24, .19], rgb('#e8443a'), 0, 8); return g; },
  ball() { const g = new Mesh(); g.ball([0, 0, 0], .24, n => (Math.atan2(n[2], n[0]) / PI * 3 + 6) % 2 < 1 ? rgb('#d8452f') : rgb('#f6efe0'), 0, 14); return g; },
  tyre() { const g = new Mesh(); g.limb([0, 0, 0], [0, -.95, 0], .025, .025, rgb('#d9c08a'), 5); for (let i = 0; i < 12; i++) { const p = q => [Math.cos(q / 12 * 2 * PI) * .3, -1.25 + Math.sin(q / 12 * 2 * PI) * .3, 0]; g.limb(p(i), p(i + 1), .1, .1, rgb('#2a2a2e'), 6); } return g; },
  wreath() { const g = new Mesh(); for (let i = 0; i < 14; i++) { const a = i / 14 * 2 * PI, q = [Math.cos(a) * .42, .1, Math.sin(a) * .42]; g.ball(q, .13, rgb('#3f7d38'), 0, 5); g.ball([q[0], .22, q[2]], .075, rgb(['#ffffff', '#f2a7c3', '#fbe28a'][i % 3]), 0, 5); } return g; },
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
/** The keeper or vet in the water: a black suit, a yellow air tank, a mask and fins. */
function diver() {
  const g = person(['#20252e', '#20252e', '#20252e', '#e8b48c']), n = g.b.length; g.limb([-.2, .95, 0], [-.2, 1.35, 0], .1, .1, rgb('#f7c531'), 8); g.box(.1, 1.55, 0, .06, .09, .19, rgb('#5fc4e8')); g.limb([.1, .98, 0], [-.1, .98, 0], .16, .16, rgb('#f7c531'), 8);
  for (let i = n; i < g.b.length; i += 8) g.b[i] = 0; for (const s of [-1, 1]) { const m = g.b.length; g.box(.16, .02, s * .1, .42, .05, .17, rgb('#f7c531')); for (let i = m; i < g.b.length; i += 8) g.b[i] = s < 0 ? 1 : 2; }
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
uniform mat4 cam, world, bones[36]; uniform vec3 sun; uniform highp int mode; out vec3 vn, vc, vr, vw;
void main(){ mat4 m = world * (bones[j.x]*w.x + bones[j.y]*w.y + bones[j.z]*w.z + bones[j.w]*w.w); vec4 q = m * vec4(p,1.); q /= q.w;
 if(mode==1){ q.xyz -= sun * (max(q.y,0.)/sun.y); q.y = .02; } vn = mat3(m)*n; vc = c; vr = p; vw = q.xyz; gl_Position = cam*q; }`;
const FS = `#version 300 es
precision highp float; in vec3 vn, vc, vr, vw; uniform vec3 sun; uniform highp int mode; uniform float grain, pool, t; out vec4 o;
float h(vec3 p){ p = fract(p*.3183+.1); p *= 17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
void main(){ if(mode==1){ o = vec4(.08,.1,.2,.34); return; }
 if(mode==3){ if(vn.y>.5){ float w = sin(vw.x*1.1+vw.z*3.4+sin(vw.x*.9-t*.5)*1.7+t*.6)*sin(vw.z*.8-vw.x*.6+sin(vw.z*1.3+t*.35)*1.5); o = vec4(vc+smoothstep(.75,1.,w)*.45+w*.04, .17+smoothstep(.75,1.,w)*.2); } // the surface of a tank
  else { float s = fract((vw.x+vw.z)*.5+vw.y*.35); o = vec4(mix(vc,vec3(1.),vc.r>.95?0.:.15+.5*step(s,.07)), vc.r>.95 ? .2 : .15+.16*step(s,.07)); } return; } vec3 n = normalize(vn); float d = dot(n,sun), l = smoothstep(-.35,1.,d);
 vec3 light = mix(vec3(.42,.45,.6), vec3(1.2,1.13,.98), l) + vec3(.06,.05,.02)*max(n.y,0.); o = vec4(vc*light*(1.+(h(floor(vr*grain))-.5)*.13),1.); if(vw.y<pool) o.rgb = mix(o.rgb, vec3(.12,.5,.64), clamp(.04+(pool-vw.y)*.1,0.,.36)); if(mode==2) o = vec4(mix(o.rgb,vec3(.1,.36,.44),.55),.5); }`;
const GVS = `#version 300 es
layout(location=0) in vec3 p; uniform mat4 cam; uniform vec4 land; out vec2 uv, xz; void main(){ xz=p.xz; uv=(p.xz-land.xy)/(land.zw-land.xy); gl_Position=cam*vec4(p,1.); }`;
const GFS = `#version 300 es
precision highp float; in vec2 uv, xz; uniform sampler2D tex; uniform float t, grid; uniform vec4 wet[16], box, tint; uniform vec4 area; out vec4 o;
void main(){ vec4 c = texture(tex,uv); if(c.a<.25) discard; if(c.a<.75){ float w = sin(xz.x*1.1+xz.y*3.4+sin(xz.x*.9-t*.5)*1.7+t*.6)*sin(xz.y*.8-xz.x*.6+sin(xz.y*1.3+t*.35)*1.5); c.rgb += smoothstep(.8,1.,w)*.16 + w*.035;
 for(int i=0;i<16;i++) if(wet[i].w>0.){ vec2 q = xz-wet[i].xy; float c1=cos(wet[i].z), s1=sin(wet[i].z), L=wet[i].w; q = vec2(c1*q.x-s1*q.y, s1*q.x+c1*q.y)/vec2(L,L*.5); // ripples around a swimmer
  float d = length(q); c.rgb += .3*smoothstep(1.9,.9,d)*smoothstep(.55,.95,sin(d*9.-t*4.+sin(q.x*5.)*.5)); } }
 if(grid>0. && xz.x>area.x && xz.y>area.y && xz.x<area.z && xz.y<area.w){ vec2 g = abs(fract((xz-area.xy)/2.+.5)-.5)*2.; c.rgb = mix(c.rgb, vec3(1.), .38*step(min(g.x,g.y),grid)); } // tile lines while building
 if(xz.x>box.x && xz.x<box.z && xz.y>box.y && xz.y<box.w){ vec2 e = min(xz-box.xy, box.zw-xz); c.rgb = mix(c.rgb, tint.rgb, min(e.x,e.y)<.16 ? .95 : tint.a); }
 o = vec4(c.rgb,1.); }`;
