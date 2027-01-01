/* What you see and touch: the camera, the loop, the buttons and the cards. */
'use strict';
const $ = id => document.getElementById(id), cv = $('view'), gl = cv.getContext('webgl2', { antialias: true, stencil: true, alpha: false });
const fail = m => { $('load').hidden = false; $('load').textContent = m; }, cash = n => (n < 0 ? '-$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US'), SLOTS = 8, keyOf = n => n ? 'zoo-pilot-' + n : 'zoo-pilot'; // where each zoo is saved
/** An element: el('button', { class: 'x', onclick }, 'text', child). Text never becomes HTML. */
const el = (tag, o = {}, ...kids) => { const e = document.createElement(tag); for (const [k, v] of Object.entries(o)) if (k.startsWith('on')) e[k] = v; else if (v !== undefined && v !== false) e.setAttribute(k, v === true && !k.startsWith('aria') ? '' : v); e.append(...kids.filter(k => k || k === 0)); return e; };

/* ===== graphics card ===== */
const program = (vs, fs) => {
  const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); gl.attachShader(p, o); }
  gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p) || 'shader');
  const u = {}; for (let i = 0; i < gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i++) { const n = gl.getActiveUniform(p, i).name; u[n.replace('[0]', '')] = gl.getUniformLocation(p, n); } return { p, u };
};
const upload = m => { // mesh to graphics memory
  const vao = gl.createVertexArray(), bufs = [], buf = (t, d) => { const b = gl.createBuffer(); bufs.push(b); gl.bindBuffer(t, b); gl.bufferData(t, d, gl.STATIC_DRAW); }; gl.bindVertexArray(vao);
  buf(gl.ARRAY_BUFFER, new Float32Array(m.v)); for (let i = 0; i < 3; i++) { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 36, i * 12); }
  buf(gl.ARRAY_BUFFER, new Uint8Array(m.b)); gl.enableVertexAttribArray(3); gl.vertexAttribIPointer(3, 4, gl.UNSIGNED_BYTE, 8, 0); gl.enableVertexAttribArray(4); gl.vertexAttribPointer(4, 4, gl.UNSIGNED_BYTE, true, 8, 4);
  buf(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(m.i)); return { vao, bufs, n: m.i.length };
};
const drop = g => { gl.deleteVertexArray(g.vao); g.bufs.forEach(b => gl.deleteBuffer(b)); };

/* ===== camera ===== */
const cam = { x: -1, z: 24, turn: 0, a: PI / 4, zoom: 20, z2: 20, to: null }, calm = matchMedia('(prefers-reduced-motion: reduce)');
let axes, dense = 1;
const size = () => {
  const dpr = Math.min(window.devicePixelRatio || 1, 3), w = innerWidth, h = innerHeight; const n = Math.max(1, Math.round(1.5 * dpr)); // one picture pixel = about 1.5 screen points
  cv.width = Math.ceil(w * dpr / n); cv.height = Math.ceil(h * dpr / n); dense = dpr / n; cv.style.width = cv.width / dense + 'px'; cv.style.height = cv.height / dense + 'px';
};
const look = () => { // classic view: 30 degrees down, one tile twice as wide as it is high
  const e = PI / 6, c = Math.cos(cam.a), s = Math.sin(cam.a), R = [c, 0, -s], back = [s * Math.cos(e), Math.sin(e), c * Math.cos(e)], U = cross(back, R), S = cam.zoom * dense;
  // keep the picture on whole pixels, so that nothing shimmers while the view follows an animal
  const o = [cam.x, 0, cam.z], u = Math.round(dot(o, R) * S) / S, v = Math.round(dot(o, U) * S) / S, sx = 2 * S / cv.width, sy = 2 * S / cv.height, d = -1 / 90;
  axes = { R, U, back, u, v }; return [R[0] * sx, U[0] * sy, back[0] * d, 0, R[1] * sx, U[1] * sy, back[1] * d, 0, R[2] * sx, U[2] * sy, back[2] * d, 0, -u * sx, -v * sy, -dot(o, back) * d, 1];
};
const project = p => [cv.width / dense / 2 + (dot(p, axes.R) - axes.u) * cam.zoom, cv.height / dense / 2 - (dot(p, axes.U) - axes.v) * cam.zoom];
/** The spot on the ground under a point of the screen. */
const spot = (sx, sy) => { const { R, U, u, v } = axes, a = u + (sx - cv.width / dense / 2) / cam.zoom, b = v + (cv.height / dense / 2 - sy) / cam.zoom, d = R[0] * U[2] - R[2] * U[0]; return [(a * U[2] - R[2] * b) / d, (R[0] * b - a * U[0]) / d]; };
const tileAt = (sx, sy) => { const [x, z] = spot(sx, sy); return [Math.floor((x - WEST) / TILE), Math.floor((z - NORTH) / TILE)]; };
const zoom = s => cam.z2 = clamp(cam.z2 * s, 6, 150), stay = () => { const a = boxOf(zoo.area); cam.x = clamp(cam.x, a[0], a[2]); cam.z = clamp(cam.z, a[1], a[3]); };

/* ===== the zoo on screen ===== */
let zoo, prog, groundProg, groundVao, groundTex, groundBuf, edge, grass, stale = true, speed = 1, tool = 'look', land = 'savanna', lift = false, chosen = null, plan = null, site = null, brush = 'water';
let town = { key: '', g: null }; // everything built for visitors, in one mesh
const kinds = [], foods = {}, people = [], staff = {}, bits = {}, pictures = {}, bodies = new Map(), yards = new Map(), ONLY = new Float32Array(ONE), STEP = new Float32Array(80);
const repaint = (x0, z0, x1, z1) => { const g = ground(zoo, x0, z0, x1, z1); gl.bindTexture(gl.TEXTURE_2D, groundTex); gl.texSubImage2D(gl.TEXTURE_2D, 0, g.i, g.j, g.W, g.H, gl.RGBA, gl.UNSIGNED_BYTE, g.px); gl.generateMipmap(gl.TEXTURE_2D); };
/** New land: make room for its picture. It is painted in pieces, the nearest first, so that a big zoo does not stop the game. */
let unpainted = [];
function lay() {
  frame(zoo); const [a, b, c, d] = LAND, [u, v, w] = PAL[zoo.terrain][1]; if (groundTex) { gl.deleteTexture(groundTex); gl.deleteVertexArray(groundVao); gl.deleteBuffer(groundBuf); }
  groundTex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, groundTex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, (c - a) * TEX, (d - b) * TEX, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  const f = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, groundTex, 0); gl.clearColor(u, v, w, 1); gl.clear(gl.COLOR_BUFFER_BIT); gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.deleteFramebuffer(f);
  groundVao = gl.createVertexArray(); gl.bindVertexArray(groundVao); gl.bindBuffer(gl.ARRAY_BUFFER, groundBuf = gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([a, 0, b, a, 0, d, c, 0, d, a, 0, b, c, 0, d, c, 0, b]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  if (edge) drop(edge); edge = upload(edgeMesh(zoo)); stale = true; unpainted = []; for (let x = a; x < c; x += 8) for (let z = b; z < d; z += 8) unpainted.push([x, z]); cover(300);
}
function cover(ms) {
  if (!unpainted.length) return; const end = performance.now() + ms, near = ([x, z]) => Math.hypot(x + 4 - cam.x, z + 4 - cam.z); unpainted.sort((p, q) => near(q) - near(p)); gl.bindTexture(gl.TEXTURE_2D, groundTex);
  do { const [x, z] = unpainted.pop(), g = ground(zoo, x, z, Math.min(x + 8, LAND[2]), Math.min(z + 8, LAND[3])); gl.texSubImage2D(gl.TEXTURE_2D, 0, g.i, g.j, g.W, g.H, gl.RGBA, gl.UNSIGNED_BYTE, g.px); } while (unpainted.length && performance.now() < end); if (!unpainted.length || unpainted.length % 16 === 0 || ms > 99) gl.generateMipmap(gl.TEXTURE_2D);
}
/** Bring the picture in line with the rules after anything was built, bought or sold. `area` is in tiles. */
function refresh(area) {
  if (area) { const b = boxOf(area); repaint(b[0] - TILE, b[1] - TILE, b[2] + TILE, b[3] + TILE); stale = true; }
  for (const p of zoo.pens) { const key = [wired(p), zoo.murk(p), zoo.levelOf(p), p.animals.some(a => KINDS[a.kind].land === 'fresh'), p.door, p.x0, p.z0, p.x1, p.z1, ...p.things.map(t => t.type + t.x + ' ' + t.z), ...zoo.tiles(p).map(t => zoo.soil[t[2]])].join(), y = yards.get(p); if (y?.key !== key) { if (y) { drop(y.g); if (y.water) drop(y.water); } const w = waterMesh(zoo, p); yards.set(p, { key, g: upload(penMesh(zoo, p)), water: w && upload(w) }); } }
  for (const [p, y] of yards) if (!zoo.pens.includes(p)) { drop(y.g); if (y.water) drop(y.water); yards.delete(p); }
  const layout = zoo.extras.map(e => [e.type, e.x, e.z, e.side]).join(); if (layout !== town.key) { if (town.g) drop(town.g); if (town.water) drop(town.water); const w = pondMesh(zoo); town = { key: layout, g: layout ? upload(extrasMesh(zoo)) : null, water: w && upload(w) }; }
  const alive = new Set();
  for (const p of zoo.pens) { const mates = p.mates ||= [];
    for (const who of p.animals) { const { id, kind } = who; alive.add(id); let a = bodies.get(id); const home = zoo.home(p, kind);
      if (!a) { a = LIVE(shape(who), home, mates, sizeOfAge(who)); a.flat = new Float32Array(576); a.who = who; a.id = id; const mum = bodies.get(who.parents[0]?.[0]); if (who.age < .5 && mum?.home === p && !mum.pen.street) { [a.x, a.z] = home.near(mum.x - Math.cos(mum.yaw) * mum.reach, mum.z + Math.sin(mum.yaw) * mum.reach); a.feet.forEach((f, j) => f.p = a.out(a.k.legs[j].toe[0], a.k.legs[j].toe[2])); a.start('idle'); } a.home = p; bodies.set(id, a); mates.push(a); }
      else a.k = shape(who); if (a.pen !== home && !a.pen.street) { const d = home.level - a.pen.level; if (a.k.wave) { a.y += d; a.base = a.y; } else a.up = undefined; a.pen = home; if (!a.k.wave && !home.pool && home.zone(a.x, a.z) === 'tank') { [a.x, a.z] = home.near(a.x, a.z); a.base = 0; a.feet.forEach((f, j) => f.p = a.out(a.k.legs[j].toe[0], a.k.legs[j].toe[2])); } a.start('walk'); } }
    for (let i = mates.length; i--;) if (!p.animals.some(a => a.id === mates[i].id)) mates.splice(i, 1);
  }
  for (const [id, a] of bodies) if (!alive.has(id)) { if (zoo.lost.includes(id)) graves.push({ x: a.x, y: a.k.wave || a.wet ? a.pen.level : a.base, z: a.z, home: a.home, left: 45 }); bodies.delete(id); } zoo.lost.length = 0;
  if (chosen && !zoo.pens.includes(chosen)) chosen = null; if (picked && !zoo.find(picked.id)) picked = null; if (info === 'shop' && !zoo.extras.includes(shop)) info = ''; card(); board();
}
const graves = []; // flowers for a while where an animal died
const plains = [], shape = w => { const i = w.kind, f = PLAIN[KINDS[i].name]; return f !== undefined && (w.age < ADULT || f && w.sex === 'f') ? plains[i] ||= fit(plain(i)) : kinds[i]; }; // built when the first one lives here
const sizeOfAge = w => w.age >= ADULT ? 1 : .45 + .55 * w.age / ADULT;
/** What the rules say about one animal, shown by its body: size, meals, and the way out of the pen and home. */
function follow(a) {
  const w = a.who, p = a.home, door = p.door && middle(p.door[1], p.door[2]); a.s = sizeOfAge(w); a.mum = a.s < 1 ? a.mates.find(o => o.id === w.parents[0]?.[0] && !o.pen.street) || null : null;
  if (w.eating && !a.eats && !a.pen.street && (a.now === 'walk' || a.now === 'idle')) a.start('eat'); a.eats = w.eating;
  if (w.loose) { const at = w.loose.z * COLS + w.loose.x; if (a.at !== at) { a.stray([...(a.pen.street || !door ? [] : [door]), middle(w.loose.x, w.loose.z)]); a.at = at; } }
  else if (a.pen.street) {
    const home = door && zoo.home(p, w.kind).near(...door);
    if (a.at >= 0) { const way = []; let c = [a.at % COLS, a.at / COLS | 0]; if (door && p.toDoor[a.at] >= 0) { while (c = zoo.down(p.toDoor, ...c)) way.push(middle(...c)); a.stray([...way, door, home]); } a.at = -1; }
    if (a.back || !door || Math.hypot(a.goal[0] - home[0], a.goal[1] - home[1]) > .1) { a.pen = zoo.home(p, w.kind); if (!a.pen.can(a.x, a.z)) { [a.x, a.z] = a.pen.near(a.x, a.z); a.feet.forEach((f, j) => f.p = a.out(a.k.legs[j].toe[0], a.k.legs[j].toe[2])); } a.start('walk'); }
  }
}
function draw(now, only) {
  const m = look(), sun = norm(add(add([0, 1.15, 0], axes.R, -.75), axes.back, .45)), px = cam.zoom * dense, W = cv.width / dense, H = cv.height / dense, seen = (x, z, r) => { const p = project([x, 1, z]); r *= cam.zoom; return p[0] > -r && p[0] < W + r && p[1] > -r && p[1] < H + r; };
  gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(...(only ? [.93, .95, .9] : PAL[zoo.terrain][1].map(v => v * .96)), 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT | gl.STENCIL_BUFFER_BIT); gl.enable(gl.DEPTH_TEST);
  const all = only ? [] : [edge, grass, town.g].filter(Boolean).map(g => ({ g, low: g, w: ONE, b: ONLY, grain: 14 })), wet = new Float32Array(64), thing = (g, w, grain) => all.push({ g, low: g, w, b: ONLY, grain }); let n = 0, wish = null;
  if (!only) for (const [p, { g }] of yards) { const b = boxOf(p); if (seen((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.hypot(b[2] - b[0], b[3] - b[1]) / 2 + 4)) thing(g, ONE, 14); }
  for (const a of only || bodies.values()) {
    if (!only && !seen(a.x, a.z, a.k.view)) { seenLast.delete(a); continue; } if (!only) seenLast.add(a);
    for (let i = 0; i < a.m.length; i++) a.flat.set(a.m[i], i * 16); const close = a.k.cell * (a.k.size || 1) * 1.5 * px > 2.2; if (close && !a.k.gpu) wish = a.k;
    all.push({ g: close && a.k.gpu || a.k.gpuLow, low: a.k.gpuLow, w: turn([0, 0, 0], [0, a.yaw], [a.x + Math.cos(a.yaw) * a.fore, a.rise + a.base, a.z - Math.sin(a.yaw) * a.fore]).map((v, i) => i < 12 ? v * a.s : v), b: a.flat, grain: a.k.grain, deep: a.deep, tank: a.k.wave || a.wet, level: a.pen.level });
    if (a.deep > .02 && !a.wet && n < 16) wet.set([a.x, a.z, a.yaw, a.reach * 1.25 * smooth(0, .6, a.deep / a.k.float)], n++ * 4);
    if (a.food?.at) { const q = a.food.s * a.s, f = turn([0, 0, 0], [0, a.yaw], a.food.at), z = q * (a.k.foodSize || 1), grow = u => f.map((v, i) => i < 12 ? v * u : v), w = grow(z); if (a.k.eatY > 1) { thing(foods.pole, grow(q), 30); w[13] += (a.k.eatY - .18) * q; } thing(foods[a.k.food], w, 30); }
  }
  if (!only) for (const p of zoo.pens) { const b = boxOf(p); if (!seen((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.hypot(b[2] - b[0], b[3] - b[1]) / 2)) continue;
    for (const q of graves) if (q.home === p) thing(bits.wreath, turn([0, 0, 0], [0, 0], [q.x, q.y, q.z]), 40);
    for (const [x, z] of p.dung) thing(bits.dung, turn([0, 0, 0], [0, x * 9], [x, 0, z]), 40);
    for (const t of p.things) if (t.type === 'ball') { const o = ballOf(t), k = p.animals.length ? 1 + (kinds[p.animals[0].kind].reach > .8 ? .5 : 0) : 1; thing(bits.ball, turn([0, 0, 0], [0, o.turn, o.spin], [o.x, .24 * k, o.z]).map((v, i) => i < 12 ? v * k : v), 20); } else if (t.type === 'tyre') { const [x, z] = centre(t); thing(bits.tyre, turn([0, 0, 0], [0, 0, (t.sway || 0) * .5 * Math.sin(now * 2.6)], [x, 2.25, z]), 30); } }
  if (!only && zoo.dirt) for (let i = 0; i < zoo.litter.length; i++) for (let k = 0; k < zoo.litter[i]; k++) { const [x, z] = middle(i % COLS, i / COLS | 0); if (seen(x, z, 2)) thing(bits.litter, turn([0, 0, 0], [0, i + k * 2], [x + Math.sin(i * 7 + k * 3) * .6, .01, z + Math.cos(i * 5 + k * 4) * .6]), 40); }
  if (!only) for (const e of zoo.extras) if (e.type === 'carousel' || e.type === 'wheel') {
    const [x, z] = middleOf(e), [u, v] = SIDES[e.side], yaw = -Math.atan2(v, u); if (!seen(x, z, 5)) continue; if (e.type === 'wheel') thing(bits.rim, turn([0, 0, 0], [-spin * .22, yaw], [x, 3.5, z]), 30); else thing(bits.roof, turn([0, 0, 0], [0, yaw + spin * .5], [x, 0, z]), 30);
    for (let i = 0; i < 6; i++) { const [a, y, b, turned] = seatOf(e.type, i, spin); thing(e.type === 'wheel' ? bits.cabin : bits.horse, turn([0, 0, 0], [0, yaw + turned], [x + a * u - b * v, y, z + a * v + b * u]), 30); }
  }
  if (!only && cam.zoom > 11) for (const e of zoo.extras) if (e.cases && seen(...middleOf(e), 6)) all.push(...residents(e, spin));
  if (!only) for (const o of zoo.staff) if (seen(o.x, o.z, 2)) { const g = o.suit ? staff.diver : staff[o.job], yaw = o.yaw || 0, lie = o.lie || 0; all.push({ g, low: g, w: turn([0, .9 * lie, 0], [0, yaw, -lie * 1.45], [o.x, (o.y || 0), o.z]), b: o, grain: 40, tank: lie > .5, level: lie > .5 ? zoo.levelOf(o.task?.pen || o.last) : 0 }); }
  if (!only) for (const g of zoo.guests) { if (!g.at || !seen(g.at[0], g.at[1], 2)) continue; const s = g.id % 5 ? 1 : .68, w = turn([0, 0, 0], [0, g.yaw], [g.at[0], g.sat ? (g.up || .5) - .84 * s : g.up || 0, g.at[1]]).map((v, i) => i < 12 ? v * s : v), b = people[g.id % people.length]; all.push({ g: b, low: b, w, b: g, grain: 40 }); if (g.balloon) thing(bits.balloon, w, 40); }
  if (!only) {
    const u = groundProg.u, building = tool !== 'look', b = plan ? boxOf(plan) : site || chosen ? boxOf(site || chosen) : [9e3, 9e3, 9e3, 9e3]; gl.useProgram(groundProg.p); gl.uniformMatrix4fv(u.cam, false, m); gl.uniform4fv(u.land, LAND); gl.uniform1f(u.t, now); gl.uniform4fv(u.wet, wet);
    gl.uniform1f(u.grid, building ? 1.2 / px : 0); gl.uniform4fv(u.area, boxOf(zoo.area)); gl.uniform4fv(u.box, b); gl.uniform4fv(u.tint, plan ? plan.no ? [.9, .2, .15, .5] : [.2, .55, 1, .45] : [1, .76, .24, 0]); gl.bindVertexArray(groundVao); gl.drawArrays(gl.TRIANGLES, 0, 6);
  }
  gl.useProgram(prog.p); gl.uniformMatrix4fv(prog.u.cam, false, m); gl.uniform3fv(prog.u.sun, sun);
  // 2: what lies under water, seen through it; 1: shadows; 0: everything else. The stencil keeps the first two from piling up.
  const distant = cam.zoom < 11; // from far away nobody sees the shadow of an animal or a visitor
  for (const mode of only ? [0] : [2, 1, 0]) {
    gl.uniform1i(prog.u.mode, mode); gl.depthFunc(mode === 2 ? gl.GREATER : gl.LESS); gl.depthMask(!mode);
    if (mode) { gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.EQUAL, 0, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.INCR); } else { gl.disable(gl.BLEND); gl.disable(gl.STENCIL_TEST); }
    for (const o of all) { if (mode && o.tank || mode === 2 && !(o.deep > .05) || mode === 1 && distant && o.b !== ONLY) continue; const g = mode ? o.low : o.g; gl.uniformMatrix4fv(prog.u.world, false, o.w); gl.uniformMatrix4fv(prog.u.bones, false, o.b.sat ? sitting(STEP) : o.b.go !== undefined ? stride(STEP, o.b.phase, o.b.go) : o.b); gl.uniform1f(prog.u.grain, o.grain); gl.uniform1f(prog.u.pool, o.tank && !only ? o.level : -99); gl.bindVertexArray(g.vao); gl.drawElements(gl.TRIANGLES, g.n, gl.UNSIGNED_INT, 0); }
  }
  if (!only) { // glass and water of the tanks last: they let the rest shine through
    gl.uniform1i(prog.u.mode, 3); gl.uniform1f(prog.u.t, now); gl.uniformMatrix4fv(prog.u.world, false, ONE); gl.uniformMatrix4fv(prog.u.bones, false, ONLY); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
    if (town.water) { gl.bindVertexArray(town.water.vao); gl.drawElements(gl.TRIANGLES, town.water.n, gl.UNSIGNED_INT, 0); }
    for (const [p, { water }] of yards) { const b = boxOf(p); if (water && seen((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, Math.hypot(b[2] - b[0], b[3] - b[1]) / 2 + 4)) { gl.bindVertexArray(water.vao); gl.drawElements(gl.TRIANGLES, water.n, gl.UNSIGNED_INT, 0); } } gl.disable(gl.BLEND);
  }
  gl.depthMask(true); gl.depthFunc(gl.LESS); return wish;
}
/** Place the visitors: they keep to their own side of the path and turn towards what they look at. */
function place(dt) {
  for (const g of zoo.guests) {
    const c = [WEST + (g.x + .5) * TILE, NORTH + (g.z + .5) * TILE], f = g.sit ? SIDES[g.sit.side] : g.face && [WEST + (g.face[0] + .5) * TILE - c[0], NORTH + (g.face[1] + .5) * TILE - c[1]], dx = g.tx - g.fx, dz = g.tz - g.fz, to = f ? Math.atan2(-f[1], f[0]) : dx || dz ? Math.atan2(-dz, dx) : g.yaw ?? PI / 2;
    g.yaw = g.yaw === undefined ? to : g.yaw + wrap(to - g.yaw) * Math.min(1, dt * 7); let p = [c[0] + g.side * 1.9, c[1] + (g.id * .37 % 1 - .5) * 1.1]; const e = g.sit, ride = e && EXTRAS[e.type].group === 'ride', tour = e?.cases && tourAt(e, g.tour - g.stay, g.id); if (tour) { p = tour; g.up = 0; } else if (ride) { const [x, y, z, turned] = seatOf(e.type, g.seat, spin), [a, b] = middleOf(e), [u, v] = SIDES[e.side]; p = [a + x * u - z * v, b + x * v + z * u]; g.up = y; g.yaw = turned - Math.atan2(v, u); } else g.up = 0; if (e && !ride && !tour) { const [a, b] = middleOf(e), [u, v] = SIDES[e.side], w = g.seat ? .38 : -.38; p = [a + u * .02 - v * w, b + v * .02 + u * w]; }
    if (g.at) { const far = Math.hypot(p[0] - g.at[0], p[1] - g.at[1]), most = 7 * dt * Math.max(1, speed); if (tour) { const to = far > .01 ? Math.atan2(g.at[1] - p[1], p[0] - g.at[0]) : tour[2]; g.yaw = g.look === undefined ? to : g.look + wrap(to - g.look) * Math.min(1, dt * 7); g.look = g.yaw; } else g.look = g.yaw; if (far > most && far < 7) p = p.map((q, i) => g.at[i] + (q - g.at[i]) * most / far); g.sat = !!e && far < .1 && e.type !== 'play' && !tour; } // a quick step to the bench and back
    const d = g.at ? Math.hypot(p[0] - g.at[0], p[1] - g.at[1]) : 0; g.at = p; g.phase = (g.phase || 0) + d * 4.6; g.go = mix(g.go || 0, d > 1e-4 ? 1 : 0, Math.min(1, dt * 9));
  }
  for (const w of zoo.staff) { const f = zoo.footing(w); if (w.task?.pen) w.last = w.task.pen; w.y = (w.y || 0) + Math.max(-2.5 * dt, Math.min(2.5 * dt, f.y - (w.y || 0))); w.lie = mix(w.lie || 0, f.swim ? 1 : 0, Math.min(1, dt * 5)); w.suit = f.swim || !!w.suit && w.y > .3; const dx = w.x - (w.px ?? w.x), dz = w.z - (w.pz ?? w.z), d = Math.hypot(dx, dz); w.px = w.x; w.pz = w.z; if (d > 1e-4) w.yaw = (w.yaw || 0) + wrap(Math.atan2(-dz, dx) - (w.yaw || 0)) * Math.min(1, dt * 9); w.phase = (w.phase || 0) + d * 4.2; w.go = mix(w.go || 0, d > 1e-4 ? 1 : w.wait > 0 && w.task ? .35 : 0, Math.min(1, dt * 9)); if (d <= 1e-4 && w.wait > 0 && w.task) w.phase += dt * 7; }
}

/* ===== loop ===== */
const seenLast = new WeakSet(); // animals in view: the others move in bigger steps, which costs a phone much less
let spin = 0, last = 0, frames = 0, since = 0, fps = 0, newsUntil = 0, built = 0, saveOk = true;
let slot = 0; try { slot = clamp(Math.floor(+localStorage.getItem('zoo-slot')) || 0, 0, SLOTS - 1); } catch { /* not saved on this device */ }
const save = () => { try { localStorage.setItem(keyOf(slot), JSON.stringify(zoo.save())); saveOk = true; } catch { saveOk = false; } };
/** What lies in a place: null when nothing, false when it cannot be read, or the saved zoo. */
const peek = n => { let t = null; try { t = localStorage.getItem(keyOf(n)); if (t === null) return null; const d = JSON.parse(t); return d && typeof d.path === 'string' && Array.isArray(d.pens) ? d : false; } catch { return t === null ? null : false; } };
const freeSlot = () => Array.from({ length: SLOTS }, (_, n) => n).find(n => n !== slot && peek(n) === null) ?? -1;
const useSlot = n => { slot = n; try { localStorage.setItem('zoo-slot', n); } catch { /* not saved on this device */ } };
const untouched = () => !zoo.pens.length && !zoo.extras.length; // nothing in it to lose
const say = (text, ms = 3500) => { $('hint').textContent = text; newsUntil = performance.now() + ms; };
function tick(ms) {
  const dt = clamp((ms - last) / 1000, 0, .05), day = zoo.day; last = ms;
  if (speed) { spin += dt; zoo.step(dt * speed); for (let i = graves.length; i--;) if ((graves[i].left -= dt * speed) < 0) graves.splice(i, 1); if (zoo.won) { zoo.won = false; party(); board(); save(); if (info === 'goals') card(); } for (const p of zoo.pens) for (const t of p.things) { if (t.type === 'ball' && p.animals.length) roll(t, zoo.home(p, p.animals[0].kind), dt); t.sway = mix(t.sway || 0, t.busy ? 1 : 0, Math.min(1, dt * 1.5)); t.busy = 0; } for (const a of bodies.values()) { follow(a); for (let i = a.pen.street ? speed : 1; i > 0; i--) if (a.pen.street || seenLast.has(a)) a.step(dt); else if ((a.owed = (a.owed || 0) + dt) > .034) { a.step(Math.min(.05, a.owed)); a.owed = 0; } } if (zoo.fresh) { zoo.fresh = false; refresh(); save(); } } place(dt); if (zoo.day !== day) card();
  const k = calm.matches ? 1 : Math.min(1, dt * 7); cam.a += (PI / 4 + cam.turn * PI / 2 - cam.a) * k; cam.zoom += (cam.z2 - cam.zoom) * k; if (cam.to) { cam.x += (cam.to[0] - cam.x) * k; cam.z += (cam.to[1] - cam.z) * k; }
  cover(6); if (stale && !touch.size) { stale = false; if (grass) drop(grass); grass = upload(grassMesh(zoo)); }
  frames++; if (ms - since > 1000) { fps = Math.round(frames * 1000 / (ms - since)); frames = 0; since = ms; board(); if (ambience?.ctx.state === 'running') ambience.update(heard()); if (Math.floor(ms / 5000) !== built) { built = Math.floor(ms / 5000); save(); if (chosen && !$('card').contains(document.activeElement)) card(); } }
  const wish = draw(ms / 1000); float();
  // shortcut: the detailed body is built on the spot, a short hitch once per kind; move it to a worker if phones stutter
  if (wish && !touch.size && Math.abs(cam.zoom - cam.z2) < .5) { const mesh = wish.fine(); wish.gpu = upload(mesh); }
  requestAnimationFrame(tick);
}

/* ===== sound ===== */
let ambience = null, soundOn = true; try { soundOn = localStorage.getItem('zoo-sound') !== 'off'; } catch { /* not saved on this device */ }
/** What can be heard here: visitors and water count when they are near the middle of the view, less from far away. */
const heard = () => {
  const far = clamp(cam.zoom / 16, .35, 1), cx = Math.floor((cam.x - WEST) / TILE), cz = Math.floor((cam.z - NORTH) / TILE), near = zoo.guests.filter(g => g.at && Math.hypot(g.at[0] - cam.x, g.at[1] - cam.z) < 14).length; let wet = 0;
  for (let z = Math.max(0, cz - 5); z <= Math.min(ROWS - 1, cz + 5); z++) for (let x = Math.max(0, cx - 5); x <= Math.min(COLS - 1, cx + 5); x++) if (zoo.wild[z * COLS + x] || zoo.soil[z * COLS + x] === 1) wet++;
  return { terrain: zoo.terrain, crowd: Math.min(1, near / 14) * far, water: Math.min(1, wet / 14) * far };
};
/** Browsers allow sound only after a touch, so every touch may start it. Off or out of sight, it stops completely. */
function sound() {
  $('sound').setAttribute('aria-pressed', soundOn); if (!window.AudioContext) return;
  if (!soundOn || document.hidden) return void ambience?.ctx.suspend().catch(() => {});
  if (!ambience) { if (!zoo || !navigator.userActivation?.hasBeenActive && navigator.userActivation) return; ambience = new Ambience(new AudioContext()); ambience.update(heard()); }
  if (ambience.ctx.state !== 'running') ambience.ctx.resume().catch(() => {});
}

/* ===== faces that pop up when something makes an animal or a visitor happy or sad ===== */
const pops = new Map(), headOf = o => o.k ? [o.x, o.k.eye.from[1] * o.s + .35 + o.rise + o.base, o.z] : [o.at[0], 2 + (o.up || 0), o.at[1]];
const pop = (who, joy, look = joy > 0 ? 'happy' : 'sad') => { pops.get(who)?.e.remove(); pops.delete(who); if (pops.size > 15) return; const e = el('i', { class: 'pop ' + look }); $('pops').append(e); pops.set(who, { e, until: performance.now() + 2600 }); };
let nag = 0;
const float = () => {
  const mark = $('mark'), a = picked && bodies.get(picked.id); mark.hidden = !a; if (a) { const [x, y] = project(headOf(a)); mark.style.transform = `translate(${x - 11}px,${y - 24}px)`; live(); }
  if (speed && performance.now() > nag) { nag = performance.now() + 5000; for (const a of bodies.values()) { const w = a.who; if (w.loose) pop(a, -1, 'loose'); else if (w.sick) pop(a, -1, 'sick'); else if (w.food < .3) pop(a, -1, 'hungry'); } }
  for (const g of zoo.guests) if (g.pop && g.at) { pop(g, g.pop); g.pop = 0; }
  for (const [who, { e, until }] of pops) { if (performance.now() > until || (who.k ? bodies.get(who.id) !== who : who.gone)) { e.remove(); pops.delete(who); continue; } const [x, y] = project(headOf(who)); e.style.transform = `translate(${x - 14}px,${y - 30}px)`; }
};
/** How everybody feels, to compare after something was built. */
const feelings = () => ({ pens: zoo.pens.map(p => [p, { ...p.moods }]), extras: zoo.extras.length, pretty: zoo.pretty });
/** Show who likes the change and who does not, and say it in words. False when it makes no difference. */
const react = was => {
  let best = null;
  for (const [p, old] of was.pens) for (const [k, m] of Object.entries(p.moods)) { const d = m - old[k]; if (!d || !(k in old)) continue; for (const a of bodies.values()) if (a.home === p && a.who.kind === +k) pop(a, d); if (!best || Math.abs(d) > Math.abs(best.d)) best = { d, text: `${KINDS[k].name} ${d > 0 ? 'likes this' : 'does not like this'}: mood ${old[k]} to ${m}` }; }
  const more = zoo.extras.length - was.extras; if (more) {
    const e = zoo.extras.at(-1), plain = more > 0 && EXTRAS[e.type].group === 'pretty' && zoo.pretty <= was.pretty; best = { text: plain ? 'It is pretty enough here already. Try another part of the path' : more > 0 ? 'Visitors like this' : 'Visitors will miss it' };
    if (!plain) { const [x, z] = more > 0 ? middle(e.x, e.z) : middle(...stroke); for (const g of zoo.guests) if (g.at && Math.hypot(g.at[0] - x, g.at[1] - z) < 14) pop(g, more); }
  }
  if (best) say(best.text); return !!best;
};

/* ===== words and numbers on the screen ===== */
const wish = () => { for (const k of new Set(site.animals.map(a => a.kind))) { const w = zoo.wishes(site, k)[0]; if (w) return `${KINDS[k].name} ${w}`; } return site.animals.length ? 'Everybody here feels at home' : 'Tap or drag to place things in the pen'; };
const next = () => { // what to do now, for somebody who has never played
  if (info === 'new') return 'Choose the land for your zoo';
  if (zoo.path.reduce((a, b) => a + b, 0) < 3) return 'Tap Path, then drag from the gate into the zoo';
  if (!zoo.housed.size && zoo.extras.some(e => e.cases && !zoo.lives(e).length)) return 'Tap your new house and buy animals for its cases';
  if (!zoo.pens.length && !zoo.housed.size) return 'Tap Pen, then drag a box beside the path';
  if (!bodies.size && !zoo.housed.size) return 'Tap your pen to buy animals';
  if (!zoo.shown.size && !zoo.housed.size) return 'No visitors can come in: tap the pen, then Connect to the gate';
  const w = zoo.pens.flatMap(p => p.animals).sort((a, b) => !!b.loose - !!a.loose).find(a => a.loose || a.sick), called = w && `${w.name} the ${KINDS[w.kind].name.toLowerCase()}`, keeper = zoo.staff.some(w => w.job === 'keeper');
  if (w?.loose) return `${called} is out! ${keeper ? 'A zookeeper is on the way' : 'Tap your money, then hire a zookeeper'}`;
  if (!keeper) return 'Tap your money, then hire a zookeeper to feed them';
  if (w && !zoo.staff.some(o => o.job === 'vet')) return `${called} is sick: tap your money, then hire a vet`;
  if (zoo.pens.some(p => p.animals.length && !p.things.length)) return 'Tap a pen, then Decorate it';
  if (zoo.shown.size > 2 && !zoo.extras.length) return 'Tap Extras: visitors want benches and food';
  const goal = zoo.wanted[0]; if (goal && zoo.day % 2) return `Goal: ${goal[1]} (${Math.min(goal[2], goal[4](zoo))} of ${goal[2]})`;
  const r = zoo.reviews.at(-1); if (!r) return 'Visitors write a review when they go home'; if (performance.now() > quoteUntil) { quoteUntil = performance.now() + 9000; quote = `“${zoo.tell(r)}” ${'★'.repeat(r.stars)}${'☆'.repeat(5 - r.stars)}`; } return quote;
};
function board() {
  const set = (id, t) => { if ($(id).textContent !== t) $(id).textContent = t; }; set('money', cash(zoo.money)); set('day', 'Day ' + zoo.day); set('stars', '★'.repeat(zoo.stars) + '☆'.repeat(5 - zoo.stars)); $('stars').setAttribute('aria-label', zoo.stars + ' of 5 stars'); set('crowd', `${zoo.guests.length} visitors`);
  const n = zoo.news.pop(); zoo.news.length = 0; if (n) say(n, 6000); else if (performance.now() > newsUntil) set('hint', tool === 'clear' ? wipe === 'water' ? 'Drag over water to remove it, in a pen or outside' : 'Drag over anything to remove it. Pens: open the pen' : tool === 'extra' ? extra === 'clear' ? 'Tap what you want to remove, money back' : TIP[EXTRAS[extra].group] : tool === 'path' ? lift ? 'Drag over paths to remove them' : 'Drag to lay a path. Two fingers move the view' : tool === 'deco' ? wish() : tool === 'grow' ? 'Drag to where the pen should end' : tool === 'pen' ? 'Drag a box. The price is for one tile' : next());
}
const TIP = { rest: 'Tired visitors rest on benches; bins keep the paths clean', food: 'Hungry visitors buy food, each has a favourite. Tap beside a path', gift: 'Happy visitors buy souvenirs, one from each kind of shop. Tap beside a path', hall: 'Small animals live in a house of glass cases. Tap beside a path, then fill the cases', ride: 'Rides draw more visitors. Tap beside a path', pretty: 'Pretty things near paths help your good name' };
let extra = 'bench', group = 'rest', wipe = 'water';
const pressed = () => { for (const b of $('tools').children) b.setAttribute('aria-pressed', b.dataset.v === tool); for (const b of $('speed').children) b.setAttribute('aria-pressed', +b.dataset.v === speed); };
function use(t) {
  tool = t; plan = null; if (t !== 'grow' && t !== 'deco') site = null; offer = null; if (t !== 'look') { chosen = picked = null; info = ''; } pressed(); newsUntil = 0; const box = $('sub'), side = t === 'extra' ? box.scrollLeft : 0, at = t === 'deco' ? box.scrollLeft : 0; box.replaceChildren(); box.hidden = t === 'look'; $('sub2').replaceChildren(); $('sub2').hidden = t !== 'deco' && t !== 'extra';
  const chip = (on, fn, ...kids) => box.append(el('button', { type: 'button', 'aria-pressed': on, onclick: () => { fn(); use(t); } }, ...kids));
  if (t === 'path') { chip(!lift, () => lift = false, 'Lay', el('small', {}, cash(PRICE.path))); chip(lift, () => lift = true, 'Remove', el('small', {}, 'money back')); }
  if (t === 'clear') { chip(wipe === 'water', () => wipe = 'water', 'Water', el('small', {}, `lake ${cash(PRICE.fill)}, pen money back`)); chip(wipe === 'all', () => wipe = 'all', 'Everything', el('small', {}, 'money back')); }
  if (t === 'extra') { const g = EXTRAS[extra]?.group || group; group = g; for (const [id, name] of Object.entries(GROUPS)) $('sub2').append(el('button', { type: 'button', 'aria-pressed': g === id, onclick: () => { extra = Object.keys(EXTRAS).find(t => EXTRAS[t].group === id); box.scrollLeft = 0; use('extra'); } }, name)); for (const [id, e] of Object.entries(EXTRAS)) if (e.group === g) chip(extra === id, () => extra = id, pictures[id].cloneNode(), e.name, el('small', {}, cash(e.price) + (e.cost ? `, ${cash(e.cost)} a day` : ''))); chip(extra === 'clear', () => extra = 'clear', 'Remove', el('small', {}, 'money back')); box.scrollLeft = side; }
  if (t === 'grow') box.append(el('button', { type: 'button', onclick: () => { const p = site; use('look'); choose(p); } }, 'Cancel'));
  if (t === 'deco') { const pick = (id, name, price, pic) => chip(brush === id, () => brush = id, pic, name, el('small', {}, price)), ids = Object.keys(THINGS), mine = ids.filter(i => THINGS[i].land === site.land), other = ids.filter(i => THINGS[i].land && THINGS[i].land !== site.land), stuff = ids.filter(i => !THINGS[i].land && !THINGS[i].tank), wet = ids.filter(i => THINGS[i].tank), tank = zoo.tilesFor(site, { water: true }), many = l => l.forEach(i => pick(i, THINGS[i].name, cash(THINGS[i].price), pictures[i].cloneNode()));
    pick('water', 'Water', cash(15), el('i', { class: 'water' })); pick('tank', 'Tank', cash(SOILS[TANK][1]), el('i', { class: 'tank' })); if (tank) many(wet); many(mine); many(stuff); pick('sand', 'Sand', cash(4), el('i', { class: 'sand' })); pick('mud', 'Mud', cash(4), el('i', { class: 'mud' })); many(other); box.scrollLeft = at;
    $('sub2').append(el('button', { type: 'button', 'aria-pressed': brush === 'clear', onclick: () => { brush = brush === 'clear' ? 'water' : 'clear'; use('deco'); } }, 'Remove'), el('button', { type: 'button', onclick: () => { const was = feelings(), spent = zoo.decorate(site); refresh(site); save(); if (!react(was)) say(spent ? `Decorated for ${cash(spent)}` : 'Nothing to add, or not enough money'); } }, 'Do it for me'), el('button', { type: 'button', onclick: () => { const p = site; use('look'); choose(p); } }, 'Done')); }
  if (t === 'pen') for (const [id, [name]] of [...Object.entries(LANDS), ['tank', ['Tank']]]) chip(land === id, () => land = id, el('i', { class: id }), name, el('small', {}, `$${+zoo.tilePrice(id).toFixed(1)}`));
  card(); board();
}
let picked = null, live = () => {}; // the animal whose card is open, and what keeps its bars moving
let info = '', sure = '', offer = null, // offer: the animal somebody wants to buy, before it is paid
  fresh = { size: 'medium', terrain: 'grass', water: 'lake' };
const twice = (id, label, ask, fn, o = {}) => el('button', { type: 'button', class: 'act' + (sure === id ? ' warn' : ''), 'data-v': id, ...(sure !== id && o), onclick: () => { if (sure === id) { sure = ''; fn(); } else { sure = id; card(); } } }, sure === id ? ask : label);
function card() {
  const c = $('card'), focus = c.contains(document.activeElement) && document.activeElement.dataset.v, top = c.scrollTop, side = c.querySelector('.shop')?.scrollLeft || 0; c.replaceChildren(); c.hidden = !(chosen || info); if (c.hidden) { sure = ''; return; }
  const act = (id, label, fn, o = {}) => el('button', { type: 'button', class: 'act', 'data-v': id, onclick: fn, ...o }, label), did = (no, area) => { if (no) say(no); sure = ''; refresh(area); save(); };
  const head = (title, sub, start) => c.append(el('header', {}, el('div', {}, el('h2', {}, title), el('p', {}, sub)), start, !(start && !zoo.pens.length) && act('close', 'Close', () => { chosen = picked = null; info = ''; card(); $('view').focus(); })));
  if (!chosen && info === 'zoos') return zoosCard(c, head, act, twice); if (!chosen && info === 'book') return bookCard(c, head, act); if (!chosen && info === 'goals') return goalsCard(c, head, act, did); if (!chosen && info === 'reviews') return reviewsCard(c, head, act, did); if (!chosen && info === 'shop') return shopCard(c, head, act, did);
  if (chosen && picked) return animalCard(c, head, act, did);
  if (chosen) {
    const p = chosen, here = [...new Set(p.animals.map(a => a.kind))]; head(zoo.isTank(p) ? 'Tank' : `${LANDS[p.land][0]} pen`, `${p.x1 - p.x0 + 1} by ${p.z1 - p.z0 + 1} tiles${p.animals.length ? `. Food ${Math.round(p.food * 100)}%${zoo.isTank(p) ? '' : `, dung ${p.dung.length}`}${p.pump ? `, water filter ${Math.round(p.filter * 100)}%` : ''}` : ''}`);
    const ask = (k, n) => { while (n > 1 && zoo.buyProblem(k, p, n)) n--; offer = { k, n }; sure = ''; card(); c.scrollTop = 0; $('card').querySelector('[data-v=buy]').focus(); };
    if (offer) { const { k, n } = offer, K = KINDS[k], no = zoo.buyProblem(k, p, n), have = p.animals.filter(a => a.kind === k).length + n, need = zoo.used(p, K) + n * K.space, size = zoo.tilesFor(p, K), back = () => { offer = null; card(); }, set = d => { offer.n += d; card(); };
      const notes = [no, !SEAS[K.land] && K.land !== p.land && `Lives in ${LANDS[K.land][0].toLowerCase()}, not in ${LANDS[p.land][0].toLowerCase()}`, have < K.herd[0] && `Lonely with fewer than ${K.herd[0]}`, have > K.herd[1] && `More than ${K.herd[1]} is a crowd`, size < need && !no && `Tight: they like ${need} tiles, this ${K.water ? 'tank' : 'pen'} has ${size}`, K.dives && SEAS[K.land] && !zoo.home(p, k).pool && `Wants a tank of ${K.swim[0]} by ${K.swim[1]} with land beside it. Decorate can build it`].filter(Boolean);
      c.append(el('div', { class: 'kind' }, kinds[k].picture.cloneNode(), el('div', { class: 'mood' }, el('b', {}, K.name), el('small', {}, `${cash(K.price)} each. ${K.herd[0] === K.herd[1] ? 'Lives alone' : `Group of ${K.herd[0]} to ${K.herd[1]}`}, ${K.space} tiles ${K.water ? 'of tank ' : ''}each${K.swim ? `, swims in a ${SEAS[K.land] ? 'tank' : 'pond'} of ${K.swim[0]} by ${K.swim[1]}` : ''}`)),
        act('less', '−', () => set(-1), { 'aria-label': 'One fewer', disabled: n < 2 }), el('b', { 'aria-live': 'polite' }, n), act('plus', '+', () => set(1), { 'aria-label': 'One more', disabled: !!zoo.buyProblem(k, p, n + 1) })), ...notes.map(t => el('p', { class: 'bad' }, t)),
        el('footer', {}, act('back', 'Cancel', back), act('buy', `Buy ${n} for ${cash(n * K.price)}`, () => { offer = null; did(zoo.buy(k, p, n)); }, { class: 'act go', disabled: !!no })));
      if (focus) (c.querySelector(`[data-v="${focus}"]:not(:disabled)`) || c.querySelector('[data-v=back]')).focus(); return; }
    if (!p.open) { const way = zoo.link(p); c.append(el('div', { class: 'kind' }, el('p', { class: 'bad mood' }, 'No visitors: no path leads from the gate to this pen.'), way && act('link', el('span', {}, 'Connect ', el('small', {}, cash(way.cost))), () => did(zoo.connect(p), { x0: 0, z0: 0, x1: COLS - 1, z1: ROWS - 1 }), { 'aria-label': 'Connect to the gate' }))); }
    for (const k of here) { const K = KINDS[k], m = p.moods[k], n = p.animals.filter(a => a.kind === k).length, no = zoo.wishes(p, k);
      c.append(el('div', { class: 'kind' }, kinds[k].picture.cloneNode(), el('div', { class: 'mood' }, el('b', {}, `${K.name} × ${n}`), el('div', { class: 'bar' }, el('span', { style: `width:${m}%`, class: m < 45 ? 'low' : m < 70 ? 'mid' : 'high' })), el('small', {}, `Mood ${m}. ${no.length ? no.slice(0, 2).join('; ').replace(/^./, s => s.toUpperCase()) : 'Feels at home'}`)),
        twice('sell' + k, el('span', {}, 'Sell ', el('small', {}, cash(K.price / 2))), 'Sell one?', () => did(zoo.sell(p, k)), { 'aria-label': `Sell a ${K.name}` }), act('more' + k, el('span', {}, 'Buy ', el('small', {}, cash(K.price))), () => ask(k, 1), { 'aria-label': `Buy another ${K.name}` })), el('div', { class: 'names', role: 'group', 'aria-label': `Every ${K.name}` }, ...p.animals.filter(a => a.kind === k).map(a => el('button', { type: 'button', class: 'act' + (zoo.trouble(a) && !a.due ? ' ill' : ''), 'data-v': 'who' + a.id, onclick: () => pick(a) }, a.name, el('small', {}, zoo.trouble(a) || (a.age < ADULT ? 'baby' : a.sex === 'f' ? 'female' : 'male')))))); }
    const wet = zoo.tilesFor(p, { water: true }), full = zoo.isTank(p), fits = K => K.water ? wet > 0 : !full && (SEAS[K.land] ? wet > 0 : K.land === p.land);
    const shop = el('div', { class: 'shop', role: 'group', 'aria-label': 'Buy an animal' }); for (const k of KINDS.map((_, i) => i).filter(i => !here.includes(i)).sort((a, b) => fits(KINDS[b]) - fits(KINDS[a]) || KINDS[a].price - KINDS[b].price)) { const K = KINDS[k]; shop.append(el('button', { type: 'button', 'data-v': 'buy' + k, class: fits(K) ? '' : 'wrong', onclick: () => ask(k, KINDS[k].herd[0]) }, kinds[k].picture.cloneNode(), el('b', {}, K.name), el('span', {}, cash(K.price)), el('small', {}, `${K.herd[0] === K.herd[1] ? 'alone' : `${K.herd[0]} to ${K.herd[1]}`}${K.water ? ', in a tank' : K.swim ? ', swims' : ''}`), el('small', {}, `${K.space} tiles each`), el('small', {}, PLACES[K.land][0]))); } c.append(shop);
    if (wet) { const now = HEIGHTS.findIndex(h => h[1] === zoo.levelOf(p)); c.append(el('div', { class: 'pick', role: 'group', 'aria-label': 'Water of the tank' }, el('b', {}, 'Water of the tank'), el('div', {}, ...HEIGHTS.map(([n], i) => act('tall' + i, n, () => { p.tall = i; zoo.changed(p); did('', p); }, { 'aria-pressed': now === i }))))); }
    c.append(el('footer', {}, act('deco', 'Decorate', () => { site = p; use('deco'); }), act('grow', 'Make bigger', () => { site = p; use('grow'); }), keeperButton(p, act, did), twice('gone', `Remove pen +${cash(zoo.worth(p))}`, p.animals.length ? 'Sell the animals too?' : 'Tap again to remove', () => { zoo.removePen(p); did('', p); })));
    const s = c.querySelector('.shop'); s.scrollLeft = side;
  } else if (info === 'new') {
    head('A new zoo', 'Paths and pens can change later. This cannot.', act('start', 'Start', () => { info = ''; if (!untouched()) { const n = freeSlot(); if (n < 0) { info = 'zoos'; card(); return say('All places are taken: remove a zoo first'); } save(); useSlot(n); } begin(new Zoo(Math.random, { ...fresh, flip: Math.random() < .5 })); save(); }, { 'aria-pressed': true })); const row = (name, key, list) => c.append(el('div', { class: 'pick', role: 'group', 'aria-label': name }, el('b', {}, name), el('div', {}, ...list.map(([id, label, note]) => el('button', { type: 'button', class: 'act', 'data-v': key + id, 'aria-pressed': fresh[key] === id, onclick: () => { fresh[key] = id; card(); } }, label, note && el('small', {}, note))))));
    row('Size', 'size', Object.entries(SIZES).map(([id, [n, , w, h]]) => [id, n, `${w} by ${h}`])); row('Terrain', 'terrain', Object.entries(TERRAINS).map(([id, [n, o]]) => [id, n])); row('Water', 'water', Object.entries(WATERS));
    const cost = TERRAINS[fresh.terrain][1], say_ = f => Object.keys(LANDS).filter(l => f(cost[l])).map(l => LANDS[l][0].toLowerCase()).join(' and '); c.append(el('p', {}, `Cheap here: ${say_(v => v < 1)} pens. Expensive: ${say_(v => v > 1)} pens.${fresh.size === 'large' ? ' A large zoo needs a fast phone.' : ''}`));
  } else {
    head('Your zoo', `Yesterday ${zoo.yesterday < 0 ? 'you lost' : 'you made'} ${cash(Math.abs(zoo.yesterday))}. Food costs ${cash(zoo.food)} and workers ${cash(zoo.wages)} a day.${zoo.upkeep ? ` Buildings cost ${cash(zoo.upkeep)} a day, shops sold ${cash(zoo.soldYesterday)} yesterday.` : ''}`); const wants = [...zoo.asked(false).slice(0, 1), ...zoo.asked(true).slice(0, 1)].map(q => q[0].toLowerCase());
    c.append(el('div', { class: 'kind' }, el('div', { class: 'mood' }, el('b', {}, zoo.reviews.length ? `Reviews: ${zoo.score.toFixed(1)} of 5 stars` : 'No reviews yet'), el('small', {}, wants.length ? `Most named: ${wants.join('; ')}` : 'Visitors write one when they go home')), act('reviews', 'Read reviews', () => { info = 'reviews'; replying = null; card(); c.scrollTop = 0; })));
    for (const [job, [name, wage]] of Object.entries(JOBS)) { const n = zoo.staff.filter(w => w.job === job).length; c.append(el('div', { class: 'kind' }, pictures[job].cloneNode(), el('div', { class: 'mood' }, el('b', {}, `${name} × ${n}`), el('small', {}, `${cash(wage)} a day. ${job === 'keeper' ? 'Feeds and cleans, about 3 pens each' : job === 'vet' ? `Cures sick animals, now ${zoo.pens.reduce((n, p) => n + p.animals.filter(a => a.sick).length, 0)}` : `Sweeps the paths, now ${Math.round(zoo.clean * 100)}% clean`}`)), n > 0 && act('fire' + job, 'Dismiss', () => { zoo.fire(job); did(); }, { 'aria-label': `Dismiss a ${name}` }), act('hire' + job, 'Hire', () => did(zoo.hire(job)), { 'aria-label': `Hire a ${name}` }))); }
    const land_ = side => { const no = zoo.buyLand(side); if (no) return say(no); lay(); did(); }; c.append(el('div', { class: 'pick', role: 'group', 'aria-label': 'Buy land' }, el('b', {}, `Buy land, ${cash(zoo.landPrice)} for four rows`), el('div', {}, ...[['west', 'West', zoo.area.x0 > 0], ['north', 'North', zoo.area.z0 > 0], ['east', 'East', zoo.area.x1 < COLS - 1]].map(([s, n, ok]) => act('land' + s, n, () => land_(s), { disabled: !ok })))));
    const shops = zoo.extras.filter(e => EXTRAS[e.type].cost); if (shops.length) c.append(el('div', { class: 'names', role: 'group', 'aria-label': 'Shops and rides' }, ...shops.map((e, i) => { const left = e.before - EXTRAS[e.type].cost - zoo.lives(e).length * 3; return act('shop' + i, EXTRAS[e.type].name, () => { shop = e; info = 'shop'; card(); c.scrollTop = 0; const [x, z] = middleOf(e); cam.to = [x, z]; }).appendChild(el('small', { class: left < 0 ? 'bad' : 'fine' }, `${left < 0 ? '' : '+'}${cash(left)}`)).parentNode; })));
    c.append(el('p', {}, `${zoo.shown.size} kind${zoo.shown.size === 1 ? '' : 's'} on show in pens and ${zoo.housed.size} in houses, average mood ${zoo.happy}, good name ${Math.round(zoo.fame * 100)} of 100, flowers or lamps along ${Math.round(zoo.pretty * 100)}% of the paths.`), el('p', {}, `${fps} frames/s with ${bodies.size} animals. ${saveOk ? 'Your zoo saves by itself.' : 'This device is not saving your zoo.'}`), el('footer', {}, act('zoos', 'My zoos', () => { save(); info = 'zoos'; card(); c.scrollTop = 0; })));
  }
  c.scrollTop = top; if (focus) c.querySelector(`[data-v="${focus}"]`)?.focus({ preventScroll: true });
}
/** Every kind of animal, by land; tap one to read what it needs. */
let book = { land: '', kind: -1 };
function bookCard(c, head, act) {
  const count = k => zoo.pens.reduce((n, p) => n + p.animals.filter(a => a.kind === k).length, 0), go = o => { Object.assign(book, o); card(); c.scrollTop = 0; }, k = book.kind, K = KINDS[k];
  if (SMALL[k]) { const S = SMALL[k], here = zoo.extras.filter(e => e.type === S.hall && zoo.lives(e).includes(k)), empty = zoo.extras.find(e => e.type === S.hall && e.cases.includes(null)), see = e => { shop = e; wanted = here.length ? null : k; info = 'shop'; card(); c.scrollTop = 0; cam.to = middleOf(e); };
    head(S.name, `${EXTRAS[S.hall].name}. ${cash(S.price)} a case. ${here.length ? 'Lives in your zoo' : 'Not in your zoo yet'}`); c.append(el('div', { class: 'kind' }, portraitOf(k), el('p', { class: 'mood' }, `Visitors: ${hearts(S.appeal * 2)}`)), el('p', {}, `Lives in a glass case of the ${EXTRAS[S.hall].name.toLowerCase()}${here.length || empty ? '' : ': tap Extras, then Houses'}. A zookeeper feeds it.`), el('footer', {}, act('all', 'All animals', () => go({ kind: -1 })), (here[0] || empty) && act('to0', here.length ? 'Show me' : 'Put it in a case', () => see(here[0] || empty)))); return; }
  if (K) {
    const n = count(k), pens = zoo.pens.filter(p => p.animals.some(a => a.kind === k)), low = l => l.map(t => THINGS[t].name.toLowerCase()).join(' or '), friends = K.with ? KINDS.filter(q => q !== K && q.with === K.with).map(q => q.name) : [], [lo, hi] = K.trees.map(v => Math.round(v * 100));
    head(K.name, `${PLACES[K.land][0]}. ${cash(K.price)}. ${n ? `You have ${n}` : 'Not in your zoo yet'}`); const row = (a, b) => el('div', {}, el('b', {}, a), el('span', {}, b));
    c.append(el('div', { class: 'kind' }, kinds[k].picture.cloneNode(), el('p', { class: 'mood' }, `Visitors: ${hearts(K.appeal)}`)), el('div', { class: 'facts' },
      row('Group', K.herd[1] === 1 ? 'lives alone' : `${K.herd[0]} to ${K.herd[1]}`), row('Space', `${K.space} tiles ${K.water ? 'of tank ' : ''}each`), row('Water', K.water ? 'lives in a tank: tap Pen, then Tank' : SEAS[K.land] ? `tank of ${K.swim[0]} by ${K.swim[1]} tiles, with land beside it` : K.dives ? `pond or tank of ${K.swim[0]} by ${K.swim[1]} tiles, it swims` : K.swim ? `pond of ${K.swim[0]} by ${K.swim[1]} tiles, it swims` : 'a little to drink'), row('Plants', `on ${lo} to ${hi}% of the ${K.water ? 'tank' : 'pen'}`), row('Plays with', low(K.toys)), K.den && row('Sleeps in', 'a shelter'), K.mud && row('Likes', 'mud'), row('Lives with', friends.join(', ') || 'only its own kind'), K.hunter && row('Careful', 'breaks out when starving or very unhappy; scares prey close by'), K.prey && row('Afraid of', 'hunters closer than 3 tiles')));
    c.append(el('footer', {}, act('all', 'All animals', () => go({ kind: -1 })), ...pens.slice(0, 3).map((p, i) => act('to' + i, pens.length > 1 ? `Show pen ${i + 1}` : 'Show me', () => choose(p))))); return;
  }
  const own = KINDS.filter((_, i) => count(i)).length; const ids = Object.keys(SMALL), lives = k => zoo.extras.some(e => zoo.lives(e).includes(k)); head('Animals', `You keep ${own + ids.filter(lives).length} of ${KINDS.length + ids.length} kinds`);
  c.append(el('div', { class: 'names all', role: 'group', 'aria-label': 'Land' }, ...[['', 'All'], ...Object.entries(PLACES).map(([l, [n]]) => [l, n]), ...Object.keys(HOUSE).map(l => [l, EXTRAS[l].name])].map(([l, n]) => act('land' + l, n, () => go({ land: l }), { 'aria-pressed': book.land === l }))));
  c.append(el('div', { class: 'grid' }, ...KINDS.map((K, i) => (!book.land || K.land === book.land) && el('button', { type: 'button', class: 'act', 'data-v': 'kind' + i, onclick: () => go({ kind: i }) }, kinds[i].picture.cloneNode(), el('b', {}, K.name), el('small', {}, count(i) ? `${count(i)} here` : cash(K.price)))), ...ids.map(k => (!book.land || SMALL[k].hall === book.land) && el('button', { type: 'button', class: 'act', 'data-v': 'kind' + k, onclick: () => go({ kind: k }) }, portraitOf(k), el('b', {}, SMALL[k].name), el('small', {}, lives(k) ? 'lives here' : cash(SMALL[k].price))))));
}
/** Three goals to choose from, and those already reached. */
function goalsCard(c, head, act, did) {
  head('Goals', `${zoo.goals.length} of ${GOALS.length} reached. No hurry, nothing is lost`);
  for (const [id, title, n, reward, count, how] of zoo.wanted) { const v = Math.min(n, count(zoo)), saved = id === 'rescue' && zoo.pens.flatMap(p => p.animals).find(a => a.saved);
    c.append(el('div', { class: 'kind' }, el('div', { class: 'mood' }, el('b', {}, title), el('div', { class: 'bar' }, el('span', { class: 'high', style: `width:${v / n * 100}%` })), el('small', {}, `${v} of ${n}. ${how}`)), id === 'rescue' ? saved ? act('see', 'See', () => pick(saved)) : act('take', 'Take in', () => did(zoo.rescue())) : false, el('b', { class: 'fine' }, '+' + cash(reward)))); }
  const done = GOALS.filter(g => zoo.goals.includes(g[0])); if (done.length) c.append(el('ol', {}, ...done.map(g => el('li', { class: 'done' }, g[1])))); if (!zoo.wanted.length) c.append(el('p', {}, 'You reached them all.'));
}
/** Every saved zoo. The open one saves by itself; a copy stays as it is, to go back to. */
function zoosCard(c, head, act, twice) {
  const full = freeSlot() < 0; head('My zoos', saveOk ? 'The open zoo saves by itself' : 'This device is not saving your zoo');
  for (let n = 0; n < SLOTS; n++) { const d = peek(n); if (d === null) continue; const v = x => Number.isFinite(x) ? x : 0, animals = d ? d.pens.reduce((s, p) => s + (Array.isArray(p?.[5]) ? p[5].length : 0), 0) : 0;
    c.append(el('div', { class: 'kind' }, el('div', { class: 'mood' }, el('b', {}, `Zoo ${n + 1}${n === slot ? ', open now' : ''}`), el('small', {}, d ? `Day ${v(d.day)}, ${animals} animals, ${cash(v(d.money))}, ${v(d.stars)} star${v(d.stars) === 1 ? '' : 's'}` : 'This one cannot be read')), n !== slot && twice('lose' + n, 'Remove', 'Lose it for good?', () => { try { localStorage.removeItem(keyOf(n)); } catch { /* not saved on this device */ } sure = ''; card(); }, { 'aria-label': `Remove zoo ${n + 1}` }), n !== slot && d && act('open' + n, 'Open', () => { const z = Zoo.load(d); if (!z) return say('This zoo cannot be opened'); save(); if (!saveOk) return say('This device is not saving: the open zoo would be lost'); useSlot(n); info = ''; begin(z); save(); }, { 'aria-label': `Open zoo ${n + 1}` }))); }
  if (full) c.append(el('p', {}, `${SLOTS} zoos is the most. Remove one to save another.`));
  c.append(el('footer', {}, act('copy', 'Save a copy', () => { const n = freeSlot(); try { localStorage.setItem(keyOf(n), JSON.stringify(zoo.save())); say(`Saved as zoo ${n + 1}. It stays as it is now`); } catch { say('No room on this device for a copy'); } card(); }, { disabled: full }), act('new', 'Start a new zoo', () => { info = 'new'; card(); c.scrollTop = 0; }, { disabled: full && !untouched() })));
}
/** What visitors wrote, newest first, and what most of them miss. */
let quote = '', quoteUntil = 0, replying = null; // the review whose answer waits for a yes
function reviewsCard(c, head, act, did) {
  const l = zoo.reviews, list = (title, q) => q.length && el('p', {}, el('b', {}, title + ' '), q.slice(0, 3).map(([n, k]) => `${n} (${k})`).join(', ')); head('Reviews', l.length ? `${zoo.score.toFixed(1)} of 5 stars, from the last ${l.length} visitors` : 'Nobody has been here yet');
  const said = r => zoo.fill(REPLIES[r.parts[0].what][0], r), todo = r => zoo.fill(REPLIES[r.parts[0].what][1], r), left = r => { const n = r.due - zoo.day; return n ? `${n} day${n > 1 ? 's' : ''} left` : 'last day'; };
  if (replying) { const r = replying, few = r.parts[0].what === 'few'; c.append(el('p', {}, `“${zoo.tell(r)}”`), el('p', {}, el('b', {}, 'You: '), `“${said(r)}”`), el('p', {}, el('b', {}, 'To do: '), few ? 'Show three more kinds, or ten in all. Small ones count half' : todo(r), `, within ${WORD} days. Kept: they come back with friends and give more stars. Broken: one star less.`), el('footer', {}, act('back', 'Cancel', () => { replying = null; card(); }), act('promise', 'Promise', () => { const no = zoo.promise(r); replying = null; did(no); c.scrollTop = 0; }, { class: 'act go' }))); return; }
  if (zoo.promises.length) c.append(el('b', {}, 'Your promises'), el('ul', { class: 'said' }, ...zoo.promises.map(r => el('li', { class: 'word' }, el('span', {}, todo(r)), el('small', {}, left(r))))));
  c.append(...[list('To repair:', zoo.asked(false)), list('Wished for:', zoo.asked(true))].filter(Boolean));
  if (zoo.base ? l.length < 50 : l.length < 10) c.append(el('p', {}, zoo.base ? 'Your old stars count too, until there are 50 reviews.' : 'The score is low until 10 visitors have written.'));
  c.append(el('ul', { class: 'said' }, ...l.slice().reverse().slice(0, 20).map(r => el('li', {}, el('span', { class: 'stars', role: 'img', 'aria-label': `${r.stars} of 5 stars${r.was ? `, before ${r.was}` : ''}` }, `${'★'.repeat(r.stars)}${'☆'.repeat(5 - r.stars)}`), el('span', {}, zoo.tell(r)), el('small', {}, `Day ${r.day}`), r.was && el('small', { class: 'reply' }, `Before: ${'★'.repeat(r.was)} “${zoo.tell({ parts: r.parts.slice(1) })}”`), r.due && el('small', { class: 'reply' }, `You: “${said(r)}”`), !zoo.promiseProblem(r) && el('span', { class: 'reply' }, act('reply', 'Reply', () => { replying = r; card(); c.scrollTop = 0; }))))));
  c.append(el('footer', {}, act('zoo', 'Back', () => { info = 'zoo'; card(); c.scrollTop = 0; })));
}
/** What a small animal looks like; the picture is taken when it is first needed. */
const portraitOf = k => {
  if (!pictures[k]) { const g = critter(SMALLS[k].body), lo = [9, 9, 9], hi = [-9, -9, -9]; for (let i = 0; i < g.v.length; i++) if (i % 9 < 3) { lo[i % 9] = Math.min(lo[i % 9], g.v[i]); hi[i % 9] = Math.max(hi[i % 9], g.v[i]); } const s = 1 / Math.max(...hi.map((v, i) => v - lo[i])); for (let i = 0; i < g.v.length; i++) if (i % 9 < 3) g.v[i] = (g.v[i] - (i % 9 === 1 ? lo[1] : (lo[i % 9] + hi[i % 9]) / 2)) * s; pictures[k] = snap(g); } // all as large as each other
  return pictures[k].cloneNode();
};
/** Whose work a pen or an animal house is: every tap takes the next keeper. */
const keeperButton = (q, act, did) => { const keepers = zoo.staff.filter(w => w.job === 'keeper'), mine = keepers.findIndex(w => w.id === q.keeper); return keepers.length > 1 && act('keeper', mine < 0 ? 'Keeper: anyone' : `Keeper: number ${mine + 1}`, () => { q.keeper = keepers[mine + 1]?.id || 0; did(); }); };
/** An animal house: its six cases, who lives there and who could. */
let wanted = null; // the small animal somebody wants to buy, before it is paid
function houseCard(c, head, act, did) {
  const e = shop, E = EXTRAS[e.type], own = zoo.lives(e), free = e.cases.indexOf(null), left = Object.keys(SMALL).filter(k => SMALL[k].hall === e.type && !own.includes(k)); head(E.name, `${own.length} of ${CASES} cases filled. Costs ${cash(E.cost + own.length * 3)} a day`);
  if (wanted && SMALL[wanted]?.hall === e.type) { const k = wanted, no = zoo.houseProblem(e, free, k); c.append(el('div', { class: 'kind' }, portraitOf(k), el('div', { class: 'mood' }, el('b', {}, SMALL[k].name), el('small', {}, `${cash(SMALL[k].price)} for a whole case`), el('small', {}, `Visitors: ${hearts(SMALL[k].appeal * 2)}`))), no && el('p', { class: 'bad' }, no), el('footer', {}, act('back', 'Cancel', () => { wanted = null; card(); }), act('buy', `Buy for ${cash(SMALL[k].price)}`, () => { wanted = null; const no = zoo.house(e, free, k); if (!no) for (const g of zoo.guests) if (g.at && Math.hypot(g.at[0] - middleOf(e)[0], g.at[1] - middleOf(e)[1]) < 14) pop(g, 1); did(no); }, { class: 'act go', disabled: !!no }))); return; }
  if (!e.open) c.append(el('p', { class: 'bad' }, 'No path leads from the gate to its open front.')); else if (own.length) c.append(el('p', { class: e.food < .25 ? 'bad' : '' }, `Food ${Math.round(e.food * 100)}%, a zookeeper brings it. Visitors paid ${cash(e.sold)} today, ${cash(e.before)} yesterday.`));
  const keeper = own.length && keeperButton(e, act, did); if (keeper) c.append(el('footer', {}, keeper));
  if (free >= 0 && left.length) c.append(el('b', {}, own.length ? 'Fill the next case' : 'Who shall live here?'), el('div', { class: 'shop', role: 'group', 'aria-label': 'Buy a small animal' }, ...left.map(k => el('button', { type: 'button', 'data-v': 'small' + k, onclick: () => { wanted = k; card(); c.scrollTop = 0; $('card').querySelector('[data-v=buy]').focus(); } }, portraitOf(k), el('b', {}, SMALL[k].name), el('span', {}, cash(SMALL[k].price))))));
  e.cases.forEach((k, i) => { if (k) c.append(el('div', { class: 'kind' }, portraitOf(k), el('b', { class: 'mood' }, SMALL[k].name), twice('out' + i, el('span', {}, 'Sell ', el('small', {}, cash(SMALL[k].price / 2))), 'Sell them?', () => did(zoo.unhouse(e, i)), { 'aria-label': `Sell the ${SMALL[k].name}` }))); });
  c.append(el('footer', {}, twice('drop', `Remove +${cash(zoo.worthOf(e))}`, own.length ? 'Sell the animals too?' : 'Tap again to remove', () => { info = ''; shop = null; did(zoo.dropExtra(e.x, e.z, true)); stale = true; })));
}
const hearts = n => '★'.repeat(Math.min(5, Math.ceil(n / 2))) + '☆'.repeat(Math.max(0, 5 - Math.ceil(n / 2)));
/** One shop or ride: what it earns, and what it asks. */
let shop = null;
function shopCard(c, head, act, did) {
  if (shop.cases) return houseCard(c, head, act, did);
  const E = EXTRAS[shop.type], open = zoo.ways[shop.type] && zoo.doors(shop.type, shop.x, shop.z).some(([i]) => zoo.toGate[i] >= 0), left = shop.before - E.cost; head(E.name, `${GROUPS[E.group]}. Costs ${cash(E.cost)} a day`);
  c.append(el('div', { class: 'kind' }, pictures[shop.type].cloneNode(), el('p', { class: 'mood' }, `Sold today: ${cash(shop.sold)}. ${shop.before ? `Yesterday: ${cash(shop.before)}, ${left < 0 ? `a loss of ${cash(-left)}` : `${cash(left)} after costs`}.` : 'Nothing sold yesterday.'}`)));
  if (!open) c.append(el('p', { class: 'bad' }, 'No path leads from the gate to this place.'));
  if (E.sale) c.append(el('div', { class: 'pick', role: 'group', 'aria-label': 'Price' }, el('b', {}, 'Price'), el('div', {}, ...FEES.map(([n, m], i) => act('fee' + i, el('span', {}, n + ' ', el('small', {}, cash(E.sale * m))), () => { shop.fee = i; did(); }, { 'aria-pressed': shop.fee === i })))), el('p', {}, ['Visitors are pleased and speak well of your zoo.', 'Everybody who wants it buys.', 'More money, but one in four walks away annoyed.'][shop.fee])); else c.append(el('p', {}, 'Free for everybody. It draws visitors and makes them happy.'));
  c.append(el('footer', {}, twice('drop', `Remove +${cash(E.price)}`, 'Tap again to remove', () => { const e = shop; info = ''; shop = null; zoo.dropExtra(e.x, e.z); did(); })));
}
/** Paper snippets for a goal. */
const party = () => { if (calm.matches) return; for (let i = 0; i < 40; i++) { const e = el('i', { class: 'snip', style: `left:${Math.random() * 100}%;background:${['#ffc23d', '#e8443a', '#2f9fc4', '#6bab3a'][i % 4]};animation-delay:${Math.random() * .5}s` }); e.onanimationend = () => e.remove(); $('pops').append(e); } };
/** Everything about one animal. */
function animalCard(c, head, act, did) {
  const a = picked, p = chosen, K = KINDS[a.kind], low = K.name.toLowerCase(), days = Math.floor(a.age), bars = {}, bar = (n, get) => { const s = el('span'), v = el('small'); bars[n] = [s, v, get]; return el('div', { class: 'stat' }, el('b', {}, n), el('div', { class: 'bar' }, s), v); };
  head(a.name, `${a.age < ADULT ? `Baby ${low}, a ${a.sex === 'f' ? 'girl' : 'boy'}` : `${a.sex === 'f' ? 'Female' : 'Male'} ${low}`}, ${days ? `${days} day${days === 1 ? '' : 's'} old` : 'born today'}${a.age < ADULT ? `, grown up at ${ADULT}` : a.age >= OLD ? '. Old, and may die soon' : ''}`);
  c.append(el('div', { class: 'kind' }, shape(a).picture.cloneNode(), el('div', { class: 'mood' }, bar('Food', () => a.food * 100), bar('Health', () => a.health * 100), bar('Mood', () => zoo.moodOf(a)))));
  const state = () => zoo.trouble(a), was = state(), cap = t => t.replace(/^./, s => s.toUpperCase()), bad = [was && !a.due ? was : '', ...zoo.wishes(p, a.kind).filter(t => !/hungry|sick/.test(t)).slice(0, 2)].filter(Boolean); c.append(el('p', { class: bad.length ? 'bad' : 'fine' }, bad.length ? cap(bad.join('; ')) : a.due ? `Expects a baby in about ${Math.ceil(a.due)} day${a.due > 1 ? 's' : ''}` : 'Is well and feels at home'));
  const person = (id, name) => { const o = zoo.find(id); return o ? act('kin' + id, name, () => pick(o)) : el('span', {}, `${name} (not here)`); }, kids = zoo.pens.flatMap(q => q.animals).filter(o => o.parents.some(q => q[0] === a.id)), row = (label, list) => c.append(el('div', { class: 'names' }, el('b', {}, label), ...list));
  if (a.parents.length) { row('Mother', [person(...a.parents[0])]); row('Father', [person(...a.parents[1] || [0, '?'])]); } if (kids.length) row('Young', kids.map(o => person(o.id, o.name)));
  if (!a.parents.length && !kids.length) c.append(el('p', {}, 'Bought, no family here yet. A happy male and female have young.'));
  c.append(el('footer', {}, act('pen', 'Whole pen', () => { picked = null; card(); }), twice('sell', `Sell for ${cash(zoo.price(a))}`, `Sell ${a.name}?`, () => { const no = zoo.sell(p, a.kind, a); if (!no) picked = null; did(no); }, { disabled: !!a.loose })));
  live = () => { for (const [s, v, get] of Object.values(bars)) { const n = Math.round(get()); if (v.textContent !== String(n)) { v.textContent = n; s.style.width = n + '%'; s.className = n < 45 ? 'low' : n < 70 ? 'mid' : 'high'; } } if (state() !== was && !sure) card(); }; live();
}
/** Open the card of one animal and bring it into view. */
const pick = a => { const p = zoo.penOf(a); if (!p) return; choose(p); picked = a; card(); $('card').scrollTop = 0; const b = bodies.get(a.id), h = $('card').offsetHeight * .5 / (cam.z2 * .5); if (b) cam.to = [b.x + Math.sin(cam.a) * h, b.z + Math.cos(cam.a) * h]; };
const choose = p => { chosen = p; picked = null; offer = null; info = ''; sure = ''; card(); const b = boxOf(p), h = $('card').offsetHeight * .5 / (cam.z2 * .5); cam.to = [(b[0] + b[2]) / 2 + Math.sin(cam.a) * h, (b[1] + b[3]) / 2 + Math.cos(cam.a) * h]; }; // keep the pen in view above the card

/* ===== fingers and mouse. One finger builds or moves the view, two always move it. ===== */
const touch = new Map(); let moved = 0, from = null, stroke = null, pans = false;
const slide = (dx, dy) => { cam.to = null; const { R } = axes, f = [-R[2], R[0]]; dx /= cam.zoom; dy /= cam.zoom * .5; cam.x -= R[0] * dx + f[0] * dy; cam.z -= R[2] * dx + f[1] * dy; stay(); }; // the view leans, so up and down cover twice the ground
/** The shop or ride under a finger. */
const shopAt = at => { let best = null, d = 1; for (const e of zoo.extras) if (EXTRAS[e.type].cost) { const [x, z] = middleOf(e), s = EXTRAS[e.type].size || 1, p = project([x, e.cases ? 1 : s * .8, z]), q = Math.hypot(p[0] - at[0], p[1] - at[1]) / Math.max(20, s * 1.1 * cam.zoom); if (q < d) { d = q; best = e; } } return best; };
const inZoo = t => { const a = zoo.area; return [clamp(t[0], a.x0, a.x1), clamp(t[1], a.z0, a.z1)]; };
const dragPen = to => { const [a, b] = [from, inZoo(to)], p = { x0: Math.min(a[0], b[0]), z0: Math.min(a[1], b[1]), x1: Math.max(a[0], b[0]), z1: Math.max(a[1], b[1]) }; p.no = zoo.penProblem(p.x0, p.z0, p.x1, p.z1, land); plan = p; say(`${p.x1 - p.x0 + 1} by ${p.z1 - p.z0 + 1} tiles, ${cash(zoo.penCost(p.x0, p.z0, p.x1, p.z1, land))}${p.no ? '. ' + p.no : ''}`); };
const dragGrow = to => { const p = site, [x, z] = inZoo(to), [x0, z0, x1, z1] = Zoo.stretch(p, x, z); plan = { x0, z0, x1, z1, x, z, no: zoo.penProblem(x0, z0, x1, z1, p.land, p) }; say(`${x1 - x0 + 1} by ${z1 - z0 + 1} tiles, ${cash(zoo.growCost(p, x0, z0, x1, z1))}${plan.no ? '. ' + plan.no : ''}`); };
/** What the brush does on one tile. A drag plants on every second tile only. */
const dab = (x, z) => { const s = ['', 'water', 'sand', 'mud', 'tank'].indexOf(brush); return s > 0 ? zoo.paint(x, z, s) : brush === 'clear' ? zoo.clear(x, z) : moved > 8 && (x + z - from[0] - from[1]) % 2 ? 'same' : zoo.place(brush, x, z); };
/** Shops are placed by a tap only; a drag sets flowers, lamps and benches on every second tile. */
const put = (x, z) => extra === 'clear' ? zoo.dropExtra(x, z) : moved > 8 && (EXTRAS[extra].size || (x + z - from[0] - from[1]) % 2) ? 'same' : zoo.addExtra(extra, x, z);
/** Where a stroke begins. The gate stands tall, so a finger on it lands on the ground behind: a new path that begins close to the gate joins it. */
const begins = () => { const [x, z] = from, [a, b] = GATE, near = [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]].some(([u, v]) => zoo.hasPath(x + u, z + v) && zoo.toGate[(z + v) * COLS + x + u] >= 0); return tool === 'path' && !lift && !near && Math.abs(x - a) + Math.abs(z - b) < 5 ? [a, b] : from; };
const dragPath = to => {
  let done = null; const was = feelings();
  for (let i = 0; i < 90; i++) {
    const [x, z] = stroke, no = tool === 'clear' ? wipe === 'water' ? zoo.drain(x, z) : zoo.remove(x, z) : tool === 'deco' ? dab(x, z) : tool === 'extra' ? put(x, z) : lift ? zoo.liftPath(x, z) : zoo.layPath(x, z);
    if (!no) done = done ? { x0: Math.min(done.x0, x - 1), z0: Math.min(done.z0, z - 1), x1: Math.max(done.x1, x + 1), z1: Math.max(done.z1, z + 1) } : { x0: x - 1, z0: z - 1, x1: x + 1, z1: z + 1 };
    else if (/money|pen|gate|fit|there|way|beside/.test(no) && (tool === 'deco' || !/already/.test(no))) say(no);
    if (x === to[0] && z === to[1]) break; stroke = Math.abs(to[0] - x) > Math.abs(to[1] - z) ? [x + Math.sign(to[0] - x), z] : [x, z + Math.sign(to[1] - z)];
  }
  if (done) { refresh(done); react(was); } // once for the whole movement: drawing a pen again is slow on a phone
};
cv.onpointerdown = e => { if (!axes) return; cv.setPointerCapture(e.pointerId); touch.set(e.pointerId, [e.clientX, e.clientY]); if (touch.size === 1) { moved = 0; pans = tool === 'look' || e.button > 0; from = inZoo(tileAt(e.clientX, e.clientY)); stroke = null; } else { pans = true; plan = null; moved = 99; } };
cv.onpointermove = e => {
  const o = touch.get(e.pointerId); if (!o) return; const n = [e.clientX, e.clientY]; moved += Math.hypot(n[0] - o[0], n[1] - o[1]);
  if (touch.size === 2) { const q = [...touch].find(([id]) => id !== e.pointerId)[1], a = Math.hypot(o[0] - q[0], o[1] - q[1]), b = Math.hypot(n[0] - q[0], n[1] - q[1]); if (a > 10) { zoom(b / a); cam.zoom = cam.z2; } slide((n[0] - o[0]) / 2, (n[1] - o[1]) / 2); }
  else if (moved > 8) { if (pans) slide(n[0] - o[0], n[1] - o[1]); else if (tool === 'pen') dragPen(tileAt(...n)); else if (tool === 'grow') dragGrow(tileAt(...n)); else { if (!stroke) { stroke = begins(); if (stroke !== from) dragPath(from); } const t = tileAt(...n); if (zoo.inside(...t)) dragPath(t); } }
  touch.set(e.pointerId, n);
};
cv.onpointerup = e => {
  if (!touch.delete(e.pointerId) || touch.size) return; const at = [e.clientX, e.clientY];
  if (plan && site) { const g = site, no = zoo.growPen(g, plan.x, plan.z); plan = null; if (no) say(no); else { use('look'); refresh(g); choose(g); save(); } }
  else if (plan) { const p = plan, no = p.no || zoo.addPen(p.x0, p.z0, p.x1, p.z1, land); plan = null; if (no) say(no); else { use('look'); refresh(p); choose(zoo.pens.at(-1)); save(); } }
  else if (moved <= 8 && (tool === 'path' || tool === 'deco' || tool === 'extra' || tool === 'clear')) { stroke = begins(); const n = zoo.extras.length; if (zoo.inside(...tileAt(...at))) dragPath(from); if (zoo.extras.length > n && zoo.extras.at(-1).cases) { shop = zoo.extras.at(-1); wanted = null; use('look'); info = 'shop'; card(); } if (tool !== 'path') save(); }
  else if (tool === 'deco' || tool === 'extra' || tool === 'clear') save();
  else if (moved <= 8 && tool === 'grow') say('Drag to where the pen should end');
  else if (moved <= 8 && tool === 'pen') say('Drag to draw the pen, at least 3 by 3 tiles');
  else if (moved <= 8) { let best = null, d = 1; for (const a of bodies.values()) { const p = project([a.x, a.k.eye.from[1] * a.s * .6 + a.base, a.z]), q = Math.hypot(p[0] - at[0], p[1] - at[1]) / Math.max(16, (a.k.wave ? a.reach : a.k.eye.from[1] * a.s) * cam.zoom * .7); if (q < d) { d = q; best = a.who; } } const pen = zoo.penAt(...tileAt(...at)); if (best) pick(best); else if (pen) choose(pen); else if (shop = shopAt(at)) { chosen = picked = wanted = null; info = 'shop'; card(); } else { chosen = picked = null; if (info !== 'new') info = ''; card(); } }
};
cv.onpointercancel = e => { touch.delete(e.pointerId); plan = null; }; cv.oncontextmenu = e => e.preventDefault();
cv.addEventListener('wheel', e => { e.preventDefault(); zoom(Math.exp(-e.deltaY * .0015)); }, { passive: false });
addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey) return; const f = { q: 'left', e: 'right', '+': 'in', '=': 'in', '-': 'out' }[e.key], d = { ArrowLeft: [60, 0], ArrowRight: [-60, 0], ArrowUp: [0, 60], ArrowDown: [0, -60] }[e.key]; if (f) $(f).click(); else if (d && axes && !$('card').contains(document.activeElement)) slide(...d); else if (e.key === 'Escape') goBack(); });
/** One step back: from an offer or an animal to the pen, from a tool or card to the zoo. False when there is nothing left to close; the Android Back button then leaves the game. */
function goBack() { if (chosen && (offer || picked)) { offer = picked = null; card(); return true; } if (!chosen && info === 'reviews' && replying) { replying = null; card(); return true; } if (!chosen && info === 'shop' && wanted) { wanted = null; card(); return true; } if (!chosen && info === 'book' && book.kind !== -1) { book.kind = -1; card(); return true; } if (tool === 'look' && !chosen && !info || info === 'new' && !zoo.pens.length) return false; use('look'); chosen = picked = null; info = ''; card(); return true; }
addEventListener('resize', () => size()); addEventListener('pagehide', () => zoo && save()); document.addEventListener('visibilitychange', () => { if (document.hidden && zoo) save(); sound(); });
for (const e of ['pointerup', 'keydown']) addEventListener(e, sound);
cv.addEventListener('webglcontextlost', e => { e.preventDefault(); if (zoo) save(); if (performance.now() < 20000) return fail('The picture was lost. Reload the page to go on.'); // so a broken graphics chip cannot reload for ever
  const again = () => { if (!document.hidden) location.reload(); }; again(); document.addEventListener('visibilitychange', again); }); // phones take the graphics away while another app is open
for (const id of ['book', 'goals']) $(id).onclick = () => { const on = info !== id || !!chosen; chosen = picked = null; use('look'); info = on ? id : ''; book.kind = -1; card(); $('card').scrollTop = 0; };
$('left').onclick = () => cam.turn--; $('right').onclick = () => cam.turn++; $('in').onclick = () => zoom(1.35); $('out').onclick = () => zoom(1 / 1.35);
$('sound').onclick = () => { soundOn = !soundOn; try { localStorage.setItem('zoo-sound', soundOn ? 'on' : 'off'); } catch { /* not saved on this device */ } sound(); }; sound();
$('board').onclick = () => { const on = !info; chosen = picked = null; use('look'); info = on ? 'zoo' : ''; card(); };
for (const b of $('tools').children) b.onclick = () => use(b.dataset.v); for (const b of $('speed').children) b.onclick = () => { speed = +b.dataset.v; pressed(); };

/* ===== start ===== */
/** Small pictures of the real models, for the buttons. */
function portrait(k) {
  const here = { spot: () => [0, 0], route: (a, b) => [b], way: (a, b) => [b], height: () => 0, cells: [], depth: () => 0, near: () => [0, 0], toys: [], deep: [], can: () => true }, keep = { ...cam }, a = LIVE(k, here); cv.width = 96; cv.height = 72; dense = 1; a.flat = new Float32Array(576); a.x = a.z = a.base = 0; a.yaw = -.35; a.feet.forEach((f, j) => f.p = a.out(k.legs[j].toe[0], k.legs[j].toe[2])); a.pose();
  const tall = k.wave ? k.top * 2.5 : k.eye.from[1] * 1.12, long = k.view, c = k.wave ? 0 : tall * .87; Object.assign(cam, { a: PI / 4, zoom: Math.min(68 / (tall * .87 + long * .25), 92 / (long * 1.05)), x: -c * .7, z: -c * .7 }); draw(0, [a]);
  const img = new Image(48, 36); img.alt = ''; img.src = cv.toDataURL(); Object.assign(cam, keep); size(); return img;
}
/** The same for a plant, a toy or a worker. */
function snap(g) { let h = .3, r = .3; for (let q = 0; q < g.v.length; q += 9) { h = Math.max(h, g.v[q + 1]); r = Math.max(r, Math.hypot(g.v[q], g.v[q + 2])); } const up = upload(g), img = portrait({ name: '', bones: ['body', 1, 2, 3, 4].map(n => ({ n, parent: -1, joint: [0, 0, 0] })), bone: { body: 0 }, legs: [], style: 'none', crouch: 0, bob: 0, roll: 0, reach: 1, mouth: 'body', tip: [0, 0, 0], sit: false, rest: [0, 0, 0], tails: 0, duty: .6, cell: 9, grain: 30, eye: { from: [0, h * .9, 0] }, view: r * 1.7, gpuLow: up }); drop(up); return img; }
/** Bring a new model to the graphics chip and take its picture. */
function fit(k) { k.gpuLow = upload(k.low); let far = 0; for (let q = 0; q < k.low.v.length; q += 9) far = Math.max(far, Math.hypot(k.low.v[q], k.low.v[q + 1], k.low.v[q + 2])); k.view = far; k.grain = clamp(60 / far, 14, 60); k.low = null; k.picture = portrait(k); return k; }
function begin(z) { zoo = z; for (const y of yards.values()) drop(y.g); yards.clear(); Object.assign(cam, { x: -1, z: ROWS - 9, to: null }); lay(); for (const a of bodies.values()) a.home.mates = null; bodies.clear(); for (const { e } of pops.values()) e.remove(); pops.clear(); chosen = picked = null; refresh(); use('look'); }
(async () => {
  if (!gl) return fail('This browser cannot show 3D pictures (WebGL 2 is missing).');
  const breathe = m => { $('load').textContent = m; return new Promise(r => setTimeout(r, 0)); };
  try {
    prog = program(VS, FS); groundProg = program(GVS, GFS); size(); await breathe('Laying the ground');
    for (const b in BITS) bits[b] = upload(BITS[b]()); for (const j in UNIFORM) staff[j] = upload(person(UNIFORM[j])); staff.diver = upload(diver()); for (const f in FOOD) foods[f] = upload(FOOD[f]()); for (const l of LOOKS) people.push(upload(person(l)));
    for (const [i, make] of MAKERS.entries()) {
      await breathe(`Waking the ${KINDS[i].name.toLowerCase()} (${i + 1} of ${MAKERS.length})`); kinds.push(fit(make()));
    }
    await breathe('Planting the trees'); for (const t in THINGS) { let g = model(t); if (t === 'ball') g = BITS.ball(); if (t === 'tyre') { g = new Mesh(); stamp(g, model(t), 0, 0); const n = g.v.length; stamp(g, BITS.tyre(), 0, 0); for (let i = n + 1; i < g.v.length; i += 9) g.v[i] += 2.25; } pictures[t] = snap(g); } for (const e in EXTRAS) pictures[e] = snap(extraModel(e)); for (const j in UNIFORM) pictures[j] = snap(person(UNIFORM[j]));
    if (window.AudioContext) prepare();
    let old = null; try { old = Zoo.load(peek(slot)); } catch { /* not readable */ } if (!old && peek(slot) !== null) { const n = freeSlot(); if (n < 0) throw Error('no place to save'); useSlot(n); } // never write over a zoo that could not be read
    begin(old || new Zoo()); if (!old) { info = 'new'; card(); } $('load').hidden = true; window.ready = true; requestAnimationFrame(t => { last = since = t; tick(t); });
  } catch (e) { fail('The zoo could not be built on this device.'); throw e; }
})();
