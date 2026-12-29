// Plan model and geometry. No DOM here, so test.js can run it in Node.
// All lengths are whole millimetres. y grows downwards, as on screen.
if (typeof module !== 'undefined') globalThis.Items = require('./items.js');
const Plan = (() => {
  const GRID = 100, MARGIN = 100, MIN_OPENING = 400, MAX_WALLS = 600, MAX_ITEMS = 400, DECK = 150, LIMIT = 200000;
  const COLORS = ['#f3c9a5', '#b9d3ea', '#f2dc8c', '#d3c4e6', '#f0b7b4', '#bfdcc9', '#d9d4ca', '#a9d6d6'];
  const PAINTS = ['#ffffff', '#f1e4c8', '#c8d6bd', '#bfd6e6', '#eec9c0', '#d08a68', '#c3c6ca', '#41597c'];
  const PAINT_NAMES = ['Putih', 'Krem', 'Hijau muda', 'Biru muda', 'Merah muda', 'Terakota', 'Abu-abu', 'Biru tua'];
  const FINISHES = ['Otomatis', 'Kayu terang', 'Kayu gelap', 'Keramik', 'Semen'];
  const DEFAULTS = {
    door: { w: 900, h: 2100, sill: 0 },
    window: { w: 1200, h: 1200, sill: 900 },
  };

  const uid = () => Math.random().toString(36).slice(2, 10);
  const dist = (p, q) => Math.hypot(p.x - q.x, p.y - q.y);
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  const ends = (f, w) => [f.nodes[w.a], f.nodes[w.b]];
  const wallLen = (f, w) => dist(...ends(f, w));
  const wallById = (f, id) => f.walls.find(w => w.id === id);
  const degree = (f, id) => f.walls.filter(w => w.a === id || w.b === id).length;

  function emptyPlan(name) {
    return { v: 1, name, height: 3000, thick: 150, floors: [emptyFloor()] };
  }
  const emptyFloor = () => ({ nodes: {}, walls: [], openings: [], rooms: [], items: [] });
  // From one floor's surface to the next: wall height plus the deck between them.
  const rise = plan => plan.height + DECK;

  // New floor above floor i, starting from the outer walls of floor i.
  function addFloor(plan, i) {
    const f = emptyFloor(), below = plan.floors[i];
    for (const o of faces(below).outlines) {
      const ids = o.loop.map(id => addNode(f, below.nodes[id]));
      ids.forEach((a, k) => f.walls.push({ id: uid(), a, b: ids[(k + 1) % ids.length] }));
    }
    normalize(plan, f);
    plan.floors.splice(i + 1, 0, f);
  }

  // ---- furniture ----
  function newItem(type, x, y) {
    const k = Items.catalog[type];
    return { id: uid(), type, x: Math.round(x), y: Math.round(y), rot: 0, w: k.w, d: k.d, color: k.color };
  }
  const axes = it => { const a = it.rot * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return [{ x: c, y: s }, { x: -s, y: c }]; };
  function corners(it) {
    const [u, v] = axes(it);
    return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => ({ x: it.x + (u.x * i * it.w + v.x * j * it.d) / 2, y: it.y + (u.y * i * it.w + v.y * j * it.d) / 2 }));
  }
  const onItem = (it, p) => { const [u, v] = axes(it), x = p.x - it.x, y = p.y - it.y; return Math.abs(x * u.x + y * u.y) <= it.w / 2 && Math.abs(x * v.x + y * v.y) <= it.d / 2; };

  // Move an item to p: beds, cupboards and the like turn their back to a near wall, and nothing stands inside a wall.
  function placeItem(plan, f, it, p) {
    const half = plan.thick / 2, near = f.walls.map(w => ({ w, s: project(p, ...ends(f, w)) })).sort((a, b) => a.s.d - b.s.d)[0];
    it.x = Math.round(p.x / 50) * 50; it.y = Math.round(p.y / 50) * 50;
    if (Items.catalog[it.type].back && near && near.s.d > 1 && near.s.d < half + it.d / 2 + 300) {
      const n = { x: (p.x - near.s.x) / near.s.d, y: (p.y - near.s.y) / near.s.d };
      it.rot = (Math.round(Math.atan2(-n.x, n.y) * 180 / Math.PI) + 360) % 360;
    }
    const [u, v] = axes(it), reach = n => Math.abs(u.x * n.x + u.y * n.y) * it.w / 2 + Math.abs(v.x * n.x + v.y * n.y) * it.d / 2;
    for (let pass = 0; pass < 2; pass++) for (const w of f.walls) {
      const [a, b] = ends(f, w), d = direction(f, w), n = { x: -d.y, y: d.x }, L = dist(a, b);
      const along = (it.x - a.x) * d.x + (it.y - a.y) * d.y, off = (it.x - a.x) * n.x + (it.y - a.y) * n.y, need = reach(n) + half;
      if (along < 10 - reach(d) || along > L + reach(d) - 10 || Math.abs(off) > need + 100) continue;
      const side = (p.x - a.x) * n.x + (p.y - a.y) * n.y < 0 ? -1 : 1;
      it.x += n.x * (side * need - off); it.y += n.y * (side * need - off);
    }
    it.x = Math.round(it.x); it.y = Math.round(it.y);
  }

  // The part of polygon `loop` that a flight of stairs takes away, just inside its edge, or null.
  function stairHole(it, loop) {
    const cut = corners(it);
    let out = loop;
    cut.forEach((a, i) => {
      const b = cut[(i + 1) % 4], side = p => (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x), src = out;
      out = [];
      src.forEach((p, k) => {
        const q = src[(k + 1) % src.length], sp = side(p), sq = side(q);
        if (sp >= 0) out.push(p);
        if ((sp >= 0) !== (sq >= 0)) out.push({ x: p.x + (q.x - p.x) * sp / (sp - sq), y: p.y + (q.y - p.y) * sp / (sp - sq) });
      });
    });
    if (out.length < 3 || area(out) < 1e4) return null;
    const mx = out.reduce((t, p) => t + p.x, 0) / out.length, my = out.reduce((t, p) => t + p.y, 0) / out.length;
    out = out.map(p => ({ x: mx + (p.x - mx) * 0.99, y: my + (p.y - my) * 0.99 }));
    return out.every(p => inside(p, loop)) ? out : null;
  }

  // Nearest point on the segment pq: along = distance from p, d = distance to c.
  function project(c, p, q) {
    const L = dist(p, q) || 1;
    const along = clamp(((c.x - p.x) * (q.x - p.x) + (c.y - p.y) * (q.y - p.y)) / L, 0, L);
    const x = p.x + (q.x - p.x) * along / L, y = p.y + (q.y - p.y) * along / L;
    return { x, y, along, L, d: Math.hypot(c.x - x, c.y - y) };
  }

  function addNode(f, p) {
    const id = uid();
    f.nodes[id] = { x: Math.round(p.x), y: Math.round(p.y) };
    return id;
  }

  function flipWall(f, w) {
    const L = wallLen(f, w);
    [w.a, w.b] = [w.b, w.a];
    // Turning the wall round swaps both the hinge end and the side the door opens to.
    for (const o of f.openings) if (o.wall === w.id) { o.pos = Math.round(L - o.pos); o.flip ^= 3; }
  }

  // Closest centre to `want` where an opening of width w fits between its neighbours, or null.
  function fitOpening(L, others, want, w) {
    let best = null, from = MARGIN;
    const blocks = others.map(o => [o.pos - o.w / 2, o.pos + o.w / 2]).sort((a, b) => a[0] - b[0]);
    for (const [lo, hi] of [...blocks, [L - MARGIN, L]]) {
      if (lo - from >= w - 0.5) {
        const c = clamp(want, from + w / 2, lo - w / 2);
        if (best === null || Math.abs(c - want) < Math.abs(best - want)) best = c;
      }
      from = Math.max(from, hi);
    }
    return best === null ? null : Math.round(best);
  }

  function mergeNodes(f) {
    const ids = Object.keys(f.nodes), to = {};
    ids.forEach((id, i) => {
      const twin = ids.slice(0, i).find(k => !to[k] && dist(f.nodes[k], f.nodes[id]) <= 10);
      if (twin) to[id] = twin;
    });
    for (const w of f.walls) { w.a = to[w.a] || w.a; w.b = to[w.b] || w.b; }
    for (const r of f.rooms) r.nodes = [...new Set(r.nodes.map(id => to[id] || id))];
    for (const id in to) delete f.nodes[id];
  }

  // Zero-length walls go; of two walls on the same corners the first keeps both sets of openings.
  function dropDoubles(f) {
    const seen = {}, keep = [];
    for (const w of f.walls) {
      if (w.a === w.b) continue;
      const key = [w.a, w.b].sort().join(), first = seen[key];
      if (!first) { seen[key] = w; keep.push(w); continue; }
      if (first.a !== w.a) flipWall(f, w);
      for (const o of f.openings) if (o.wall === w.id) o.wall = first.id;
    }
    f.walls = keep;
  }

  // Cut walls wherever another corner or wall touches them. Returns true if anything was cut.
  function splitWalls(f) {
    const cuts = new Map(), cut = (w, id) => cuts.set(w, (cuts.get(w) || new Set()).add(id));
    for (const w of f.walls) {
      const [p, q] = ends(f, w);
      for (const id in f.nodes) {
        if (id === w.a || id === w.b) continue;
        const s = project(f.nodes[id], p, q);
        if (s.d <= 5 && s.along > 5 && s.along < s.L - 5) cut(w, id);
      }
    }
    f.walls.forEach((u, i) => {
      const [p, q] = ends(f, u);
      for (const w of f.walls.slice(i + 1)) {
        const [r, s] = ends(f, w);
        const den = (q.x - p.x) * (s.y - r.y) - (q.y - p.y) * (s.x - r.x);
        if (!den) continue;
        const t = ((r.x - p.x) * (s.y - r.y) - (r.y - p.y) * (s.x - r.x)) / den;
        const k = ((r.x - p.x) * (q.y - p.y) - (r.y - p.y) * (q.x - p.x)) / den;
        const Lu = dist(p, q), Lw = dist(r, s);
        if (t * Lu <= 5 || (1 - t) * Lu <= 5 || k * Lw <= 5 || (1 - k) * Lw <= 5) continue;
        const id = addNode(f, { x: p.x + t * (q.x - p.x), y: p.y + t * (q.y - p.y) });
        cut(u, id); cut(w, id);
      }
    });
    for (const [w, ids] of cuts) {
      const [p, q] = ends(f, w);
      const at = [...ids].map(id => ({ id, d: project(f.nodes[id], p, q).along })).sort((a, b) => a.d - b.d);
      at.push({ id: w.b, d: dist(p, q) });
      const mine = f.openings.filter(o => o.wall === w.id);
      let from = 0, a = w.a;
      at.forEach((c, i) => {
        const part = i ? { id: uid(), a, b: c.id } : Object.assign(w, { b: c.id });
        if (i) f.walls.push(part);
        for (const o of mine) if (o.pos >= from && (o.pos < c.d || i === at.length - 1)) { o.next = [part.id, Math.round(o.pos - from)]; }
        from = c.d; a = c.id;
      });
      for (const o of mine) { if (o.next) [o.wall, o.pos] = o.next; delete o.next; }
    }
    return cuts.size > 0;
  }

  // A corner that only joins two halves of one straight wall is not a corner.
  function healStraight(f) {
    for (const id of Object.keys(f.nodes)) {
      const ws = f.walls.filter(w => w.a === id || w.b === id);
      if (ws.length !== 2) continue;
      const [u, w] = ws;
      if (u.b !== id) flipWall(f, u);
      if (w.a !== id) flipWall(f, w);
      if (u.a === w.b) continue;
      const s = project(f.nodes[id], f.nodes[u.a], f.nodes[w.b]);
      if (s.d > 2 || s.along <= 0 || s.along >= s.L) continue;
      const L = wallLen(f, u);
      for (const o of f.openings) if (o.wall === w.id) { o.wall = u.id; o.pos = Math.round(o.pos + L); }
      u.b = w.b;
      f.walls.splice(f.walls.indexOf(w), 1);
    }
  }

  // Make the drawing consistent after any edit. Returns how many openings no longer fit and were removed.
  function normalize(plan, f) {
    for (let i = 0; i < 12; i++) { mergeNodes(f); dropDoubles(f); if (!splitWalls(f)) break; }
    healStraight(f);
    const used = new Set(f.walls.flatMap(w => [w.a, w.b]));
    for (const id in f.nodes) if (!used.has(id)) delete f.nodes[id];
    const kept = [];
    for (const o of f.openings) {
      const w = wallById(f, o.wall);
      if (!w) continue;
      o.sill = o.type === 'door' ? 0 : clamp(o.sill, 0, plan.height - MIN_OPENING);
      o.h = clamp(o.h, MIN_OPENING, plan.height - o.sill);
      const L = wallLen(f, w), others = kept.filter(k => k.wall === o.wall);
      let pos = fitOpening(L, others, o.pos, o.w);
      if (pos === null && L - 2 * MARGIN >= MIN_OPENING && !others.length) {
        o.w = Math.min(o.w, Math.floor(L - 2 * MARGIN));
        pos = fitOpening(L, others, o.pos, o.w);
      }
      if (pos === null) continue;
      o.pos = pos;
      kept.push(o);
    }
    const lost = f.openings.length - kept.length;
    f.openings = kept;
    syncRooms(f);
    return lost;
  }

  const area = poly => poly.reduce((s, p, i) => {
    const q = poly[(i + 1) % poly.length];
    return s + (p.x * q.y - q.x * p.y) / 2;
  }, 0);

  function inside(c, poly) {
    let hit = false;
    poly.forEach((p, i) => {
      const q = poly[(i + 1) % poly.length];
      if ((p.y > c.y) !== (q.y > c.y) && c.x < (q.x - p.x) * (c.y - p.y) / (q.y - p.y) + p.x) hit = !hit;
    });
    return hit;
  }

  // Move every edge of a positive-area polygon inwards by d (outwards if d < 0).
  function inset(poly, d) {
    const n = poly.length, normal = (p, q) => { const L = dist(p, q) || 1; return { x: -(q.y - p.y) / L, y: (q.x - p.x) / L }; };
    return poly.map((p, i) => {
      const a = normal(poly[(i + n - 1) % n], p), b = normal(p, poly[(i + 1) % n]);
      const k = 1 + a.x * b.x + a.y * b.y;
      return k < 0.1 ? { x: p.x + a.x * d, y: p.y + a.y * d } : { x: p.x + (a.x + b.x) * d / k, y: p.y + (a.y + b.y) * d / k };
    });
  }

  // Walk the closed loops. rooms: positive loops with holes; outlines: outer edge of each separate building part.
  function faces(f) {
    const near = {};
    for (const w of f.walls) { (near[w.a] ||= new Set()).add(w.b); (near[w.b] ||= new Set()).add(w.a); }
    for (let again = true; again;) {
      again = false;
      for (const id in near) if (near[id].size < 2) {
        for (const k of near[id]) near[k].delete(id);
        delete near[id]; again = true;
      }
    }
    const order = {};
    for (const id in near) {
      const p = f.nodes[id], ang = k => Math.atan2(f.nodes[k].y - p.y, f.nodes[k].x - p.x);
      order[id] = [...near[id]].sort((a, b) => ang(a) - ang(b));
    }
    const done = new Set(), rooms = [], outlines = [];
    for (const a in order) for (const b of order[a]) {
      if (done.has(a + '>' + b)) continue;
      const loop = [];
      for (let u = a, v = b; !done.has(u + '>' + v);) {
        done.add(u + '>' + v); loop.push(u);
        const o = order[v], next = o[(o.indexOf(u) + o.length - 1) % o.length];
        u = v; v = next;
      }
      const poly = loop.map(id => f.nodes[id]), A = area(poly);
      if (A > 1) rooms.push({ loop, poly, area: A, holes: [] });
      else if (A < -1) outlines.push({ loop, poly: poly.slice().reverse() });
    }
    for (const o of outlines) {
      const host = rooms.filter(r => !r.loop.some(id => o.loop.includes(id)) && inside(o.poly[0], r.poly))
        .sort((a, b) => a.area - b.area)[0];
      if (host) { host.holes.push(o.poly); o.inner = true; }
    }
    return { rooms, outlines: outlines.filter(o => !o.inner) };
  }

  // Clear floor area in m², between wall faces.
  const netArea = (room, thick) => Math.max(0,
    area(inset(room.poly, thick / 2)) - room.holes.reduce((s, h) => s + area(inset(h, -thick / 2)), 0)) / 1e6;

  // A roomy spot for the label: the centroid if it is good enough, else the best of a coarse grid.
  function labelPoint(room) {
    const loops = [room.poly, ...room.holes];
    const score = c => !inside(c, room.poly) || room.holes.some(h => inside(c, h)) ? -1
      : Math.min(...loops.flatMap(l => l.map((p, i) => project(c, p, l[(i + 1) % l.length]).d)));
    const xs = room.poly.map(p => p.x), ys = room.poly.map(p => p.y);
    const x0 = Math.min(...xs), y0 = Math.min(...ys), dx = Math.max(...xs) - x0, dy = Math.max(...ys) - y0;
    const mid = { x: x0 + dx / 2, y: y0 + dy / 2 };
    let best = mid, top = score(mid) * 1.25;
    for (let i = 1; i < 12; i++) for (let j = 1; j < 12; j++) {
      const c = { x: x0 + dx * i / 12, y: y0 + dy * j / 12 }, s = score(c);
      if (s > top) { best = c; top = s; }
    }
    return { x: Math.round(best.x), y: Math.round(best.y) };
  }

  // Keep names and colours attached to rooms: same corners first, else the old label spot.
  function syncRooms(f) {
    const found = faces(f).rooms, left = new Set(f.rooms), key = ids => [...ids].sort().join();
    const byKey = new Map(f.rooms.map(r => [key(r.nodes), r]));
    const take = r => { if (r) left.delete(r); return r; };
    const info = found.map(r => take(byKey.get(key(r.loop))));
    found.forEach((r, i) => { info[i] ||= take([...left].find(o => inside(o, r.poly) && !r.holes.some(h => inside(o, h)))); });
    let n = f.rooms.length;
    const now = found.map((r, i) => {
      const used = c => [...f.rooms, ...info.filter(Boolean)].filter(o => o.color === c).length;
      const own = info[i] || (info[i] = { name: `Ruangan ${++n}`, color: COLORS.map((_, c) => c).sort((a, b) => used(a) - used(b))[0] });
      return { name: own.name, color: own.color, finish: own.finish || 0, paint: own.paint || 0, nodes: [...new Set(r.loop)], ...labelPoint(r) };
    });
    // A room whose wall is missing for a moment keeps its name until something else covers its spot.
    const waiting = [...left].filter(o => !found.some(r => inside(o, r.poly))).slice(-50);
    f.rooms = [...now, ...waiting];
  }

  // Rooms for drawing: geometry joined to its stored name and colour (syncRooms keeps the same order).
  const roomViews = f => {
    const all = faces(f);
    return { ...all, rooms: all.rooms.map((r, i) => ({ ...r, i, info: f.rooms[i] })).filter(r => r.info) };
  };

  // Corners that must move along so that square rooms stay square: follow walls at the given angle.
  function chain(f, starts, dir, stop) {
    const set = new Set(starts), todo = [...starts];
    while (todo.length) {
      const id = todo.pop();
      for (const w of f.walls) {
        if (w.a !== id && w.b !== id) continue;
        const other = w.a === id ? w.b : w.a, [p, q] = ends(f, w), L = dist(p, q) || 1;
        if (other === stop || set.has(other)) continue;
        if (Math.abs((q.x - p.x) * dir.y - (q.y - p.y) * dir.x) / L < 0.01) { set.add(other); todo.push(other); }
      }
    }
    return [...set];
  }
  const direction = (f, w) => { const [p, q] = ends(f, w), L = dist(p, q) || 1; return { x: (q.x - p.x) / L, y: (q.y - p.y) / L }; };

  function move(f, ids, dx, dy) {
    for (const id of ids) { const n = f.nodes[id]; n.x = Math.round(n.x + dx); n.y = Math.round(n.y + dy); }
  }

  // Corner a stays; corner b and the walls square to this one shift.
  function setLength(f, w, L) {
    const d = direction(f, w), by = L - wallLen(f, w);
    move(f, chain(f, [w.b], { x: -d.y, y: d.x }, w.a), d.x * by, d.y * by);
  }

  // The corners of the whole straight line this wall belongs to.
  const lineNodes = (f, w) => chain(f, [w.a, w.b], direction(f, w));

  // Where a finger at c should land. r = catch radius. from = start of the wall being drawn.
  function snap(f, c, r, from, skip = []) {
    let best = null;
    for (const id in f.nodes) {
      const d = dist(c, f.nodes[id]);
      if (!skip.includes(id) && d <= r && (!best || d < best.d)) best = { ...f.nodes[id], d, on: 'node' };
    }
    if (best) return best;
    const g = v => Math.round(v / GRID) * GRID;
    let dir = null, free = { x: g(c.x), y: g(c.y), on: 'grid' };
    if (from && dist(from, c) > GRID / 2) {
      const a = Math.atan2(c.y - from.y, c.x - from.x), step = Math.PI / 4, k = Math.round(a / step);
      if (Math.abs(a - k * step) < 0.14) {
        dir = { x: Math.round(Math.cos(k * step)), y: Math.round(Math.sin(k * step)) };
        const n = dir.x && dir.y ? 2 : 1;
        const m = Math.max(1, Math.round(((c.x - from.x) * dir.x + (c.y - from.y) * dir.y) / n / GRID)) * GRID;
        free = { x: from.x + dir.x * m, y: from.y + dir.y * m, on: 'angle' };
      }
    }
    for (const w of f.walls) {
      if (skip.includes(w.a) || skip.includes(w.b)) continue;
      const [p, q] = ends(f, w), s = project(c, p, q);
      if (s.d > r || (best && s.d >= best.d)) continue;
      let hit = { x: s.x, y: s.y };
      const den = dir && dir.x * (q.y - p.y) - dir.y * (q.x - p.x);
      if (den) {
        const t = ((p.x - from.x) * (q.y - p.y) - (p.y - from.y) * (q.x - p.x)) / den;
        const x = { x: from.x + dir.x * t, y: from.y + dir.y * t };
        if (project(x, p, q).d < 1 && dist(x, c) <= r * 1.5) hit = x;
      } else if (Math.abs(p.x - q.x) < 1) hit.y = clamp(g(hit.y), Math.min(p.y, q.y), Math.max(p.y, q.y));
      else if (Math.abs(p.y - q.y) < 1) hit.x = clamp(g(hit.x), Math.min(p.x, q.x), Math.max(p.x, q.x));
      best = { x: Math.round(hit.x), y: Math.round(hit.y), d: s.d, on: 'wall' };
    }
    if (best) return best;
    // Line up with corners already drawn, along the axes the wall may still move on.
    free.align = [];
    for (const [k, other] of [['x', 'y'], ['y', 'x']]) {
      if (dir && (!dir[k] || dir[other])) continue;
      let near = null;
      for (const id in f.nodes) {
        const n = f.nodes[id], d = Math.abs(n[k] - c[k]);
        if (!skip.includes(id) && d <= r * 0.75 && (!near || d < near.d) && !(from && n.x === from.x && n.y === from.y)) near = { n, d };
      }
      if (near && !(dir && Math.abs(near.n[k] - from[k]) < GRID)) { free[k] = near.n[k]; free.align.push(near.n); }
    }
    return free;
  }

  // Solid blocks of one wall up to height H: x along the wall, y upwards.
  function wallBlocks(L, openings, H) {
    const out = [], add = (x0, x1, y0, y1) => { if (x1 - x0 > 0.5 && Math.min(y1, H) - y0 > 0.5) out.push({ x0, x1, y0, y1: Math.min(y1, H) }); };
    let x = 0;
    for (const o of [...openings].sort((a, b) => a.pos - b.pos)) {
      const x0 = o.pos - o.w / 2, x1 = o.pos + o.w / 2;
      add(x, x0, 0, H); add(x0, x1, 0, o.sill); add(x0, x1, o.sill + o.h, H);
      x = x1;
    }
    add(x, L, 0, H);
    return out;
  }

  // Trust boundary: pasted text and stored rows pass through here. Throws on anything unusable.
  function clean(raw) {
    const num = (v, lo, hi) => { if (typeof v !== 'number' || !Number.isFinite(v)) throw Error('angka tidak valid'); return Math.round(clamp(v, lo, hi)); };
    const text = (v, d) => (typeof v === 'string' && v.trim() ? v.trim().slice(0, 60) : d);
    const id = v => { if (typeof v !== 'string' || !/^[a-z0-9]{1,16}$/.test(v)) throw Error('id tidak valid'); return v; };
    const list = v => { if (!Array.isArray(v) || v.length > MAX_WALLS) throw Error('daftar tidak valid'); return v; };
    if (!raw || raw.v !== 1) throw Error('bukan data denah');
    const plan = { v: 1, name: text(raw.name, 'Denah'), height: num(raw.height, 2000, 6000), thick: num(raw.thick, 50, 400), floors: [] };
    if (!list(raw.floors).length) throw Error('tidak ada lantai');
    for (const r of raw.floors) {
      const f = { nodes: Object.create(null), walls: [], openings: [], rooms: [], items: [] };
      for (const [k, n] of list(Object.entries(r.nodes || {}))) f.nodes[id(k)] = { x: num(n?.x, -LIMIT, LIMIT), y: num(n?.y, -LIMIT, LIMIT) };
      for (const w of list(r.walls)) {
        if (!f.nodes[w?.a] || !f.nodes[w?.b]) throw Error('dinding tanpa sudut');
        f.walls.push({ id: id(w.id), a: w.a, b: w.b });
      }
      for (const o of list(r.openings)) f.openings.push({
        id: id(o?.id), wall: id(o.wall), type: o.type === 'door' ? 'door' : 'window', pos: num(o.pos, 0, LIMIT),
        w: num(o.w, MIN_OPENING, 6000), h: num(o.h, MIN_OPENING, 6000), sill: num(o.sill, 0, 6000), flip: num(o.flip, 0, 3),
      });
      for (const m of list(r.rooms)) f.rooms.push({
        name: text(m?.name, 'Ruangan'), color: num(m.color, 0, COLORS.length - 1),
        finish: num(m.finish ?? 0, 0, FINISHES.length - 1), paint: num(m.paint ?? 0, 0, PAINTS.length - 1),
        nodes: list(m.nodes).map(id), x: num(m.x, -LIMIT, LIMIT), y: num(m.y, -LIMIT, LIMIT),
      });
      // Plans saved before furniture existed have no items.
      for (const t of list(r.items ?? [])) if (Object.hasOwn(Items.catalog, t?.type)) f.items.push({
        id: id(t.id), type: t.type, x: num(t.x, -LIMIT, LIMIT), y: num(t.y, -LIMIT, LIMIT), rot: num(t.rot, 0, 359),
        w: num(t.w, 200, 8000), d: num(t.d, 200, 8000), color: num(t.color, 0, Items.PAINT.length - 1),
      });
      normalize(plan, f);
      plan.floors.push(f);
    }
    return plan;
  }

  // ---- made-up example homes ----
  function draft(plan, f, walls, openings, rooms, items) {
    for (const [x0, y0, x1, y1] of walls) f.walls.push({ id: uid(), a: addNode(f, { x: x0, y: y0 }), b: addNode(f, { x: x1, y: y1 }) });
    normalize(plan, f);
    for (const [type, x, y, flip = 0, size = {}] of openings) {
      const w = f.walls.find(k => project({ x, y }, ...ends(f, k)).d < 1);
      f.openings.push({ id: uid(), wall: w.id, type, pos: Math.round(project({ x, y }, ...ends(f, w)).along), ...DEFAULTS[type], flip, ...size });
    }
    const found = faces(f).rooms;
    for (const [x, y, name, color, finish = 0, paint = 0] of rooms) Object.assign(f.rooms[found.findIndex(r => inside({ x, y }, r.poly))], { name, color, finish, paint });
    for (const [type, x, y, rot = 0, more = {}] of items) f.items.push({ ...newItem(type, x, y), rot, ...more });
    normalize(plan, f);
  }
  const frame = (w, h) => [[0, 0, w, 0], [w, 0, w, h], [w, h, 0, h], [0, h, 0, 0]];

  function sample() {
    const plan = emptyPlan('Contoh rumah tipe 45');
    draft(plan, plan.floors[0], [...frame(7500, 6000), [3000, 0, 3000, 6000], [0, 3000, 3000, 3000], [5700, 0, 5700, 2500], [5700, 2500, 7500, 2500]],
      [['door', 4000, 6000, 2], ['window', 6000, 6000, 0, { w: 1800 }], ['window', 1500, 6000], ['window', 1500, 0], ['door', 3000, 2300], ['door', 3000, 3700, 1],
        ['door', 6500, 2500, 0, { w: 700 }], ['window', 6600, 0, 0, { w: 600, h: 500, sill: 1700 }], ['door', 3700, 0, 1, { w: 800 }], ['window', 4900, 0, 0, { w: 1000, h: 1000, sill: 1100 }], ['window', 7500, 4300]],
      [[1500, 1500, 'Kamar anak', 1, 1, 3], [1500, 4500, 'Kamar utama', 0, 2, 2], [4500, 4500, 'Ruang tamu & dapur', 2, 1, 1], [6600, 1200, 'Kamar mandi', 7, 3, 0]],
      [['bed1', 600, 1100], ['desk', 2300, 375], ['bed2', 1125, 4500, 90], ['wardrobe', 2175, 5625, 180, { w: 1300 }],
        ['sink', 4800, 375], ['stove', 5325, 975, 90], ['fridge', 3415, 1500, 270], ['sofa', 6975, 4300, 90], ['rug', 5700, 4300, 90, { w: 1900 }], ['coffee', 5900, 4300, 90], ['tv', 3275, 5000, 270, { w: 1200 }], ['plant', 7125, 5625],
        ['toilet', 7085, 1000, 90], ['basin', 6100, 315, 0, { w: 500 }], ['tree', -900, 7300]]);
    return plan;
  }

  function sampleTall() {
    const plan = emptyPlan('Contoh rumah 2 lantai');
    draft(plan, plan.floors[0], [...frame(8000, 9000), [3200, 5400, 3200, 9000], [0, 5400, 3200, 5400], [5900, 0, 5900, 2400], [5900, 2400, 8000, 2400]],
      [['door', 4100, 9000, 2, { w: 1000 }], ['window', 6300, 9000, 0, { w: 2200, h: 1600, sill: 600 }], ['window', 1600, 9000, 0, { w: 1600 }], ['door', 3200, 6300], ['door', 7200, 2400, 0, { w: 750 }], ['window', 7000, 0, 0, { w: 600, h: 500, sill: 1700 }], ['window', 2400, 0, 0, { w: 1800, h: 1000, sill: 1100 }], ['door', 5000, 0, 1], ['window', 8000, 6600, 0, { w: 2000 }], ['window', 0, 7200]],
      [[1600, 7000, 'Kamar tamu', 0, 1, 2], [5000, 7000, 'Ruang keluarga', 2, 1, 1], [7000, 1000, 'Kamar mandi', 7, 3, 3]],
      [['bed2', 1125, 7500, 90], ['wardrobe', 1500, 5775], ['sink', 1000, 375], ['stove', 1800, 375], ['counter', 2700, 375], ['fridge', 3650, 415], ['dining', 2600, 2500], ['chair', 2200, 3150, 180], ['chair', 3000, 3150, 180], ['chair', 2200, 1850], ['chair', 3000, 1850],
        ['stairs', 575, 3850, 0, { d: 2900 }], ['sofa', 7475, 6600, 90], ['rug', 6000, 6600, 90], ['coffee', 6200, 6600, 90], ['tv', 3475, 7400, 270], ['armchair', 6200, 4900], ['plant', 7600, 8600], ['toilet', 7585, 700, 90], ['shower', 6425, 525], ['car', 10200, 6000], ['tree', -1500, 9000], ['tree', 10400, 700, 0, { w: 2000, d: 2000 }]]);
    const up = emptyFloor();
    plan.floors.push(up);
    draft(plan, up, [...frame(8000, 9000), [4000, 5400, 4000, 9000], [0, 5400, 8000, 5400], [5000, 0, 5000, 2600], [5000, 2600, 8000, 2600]],
      [['window', 2000, 9000, 0, { w: 1800 }], ['window', 6000, 9000, 0, { w: 1800 }], ['door', 3300, 5400, 2], ['door', 4800, 5400, 2], ['door', 5600, 2600, 0, { w: 750 }], ['window', 6500, 0, 0, { w: 600, h: 500, sill: 1700 }], ['window', 2500, 0, 0, { w: 2200 }], ['window', 8000, 7200], ['window', 0, 7200], ['window', 8000, 4000]],
      [[2000, 7000, 'Kamar utama', 0, 2, 2], [6000, 7000, 'Kamar anak', 1, 1, 4], [2500, 4000, 'Ruang santai', 3, 1, 1], [6500, 1000, 'Kamar mandi atas', 7, 3, 3]],
      [['bed2', 1125, 7200, 90], ['wardrobe', 1000, 5775], ['night', 300, 8450, 90], ['bed1', 7425, 6500], ['desk', 6000, 8625, 180], ['chair', 6000, 8100, 0], ['rug', 5600, 7200, 0, { w: 1500, d: 1200, color: 3 }], ['shelf', 2800, 235, 0], ['sofa', 2600, 4875, 180], ['lamp', 4000, 5100], ['tub', 6900, 450], ['toilet', 7585, 1700, 90], ['basin', 5400, 315]]);
    return plan;
  }

  return { COLORS, PAINTS, PAINT_NAMES, FINISHES, DEFAULTS, GRID, DECK, MAX_WALLS, MAX_ITEMS, rise, addFloor, newItem, corners, onItem, placeItem, stairHole, sampleTall, uid, dist, clamp, ends, wallLen, wallById, degree, emptyPlan, project, addNode, flipWall,
    fitOpening, normalize, faces, roomViews, inset, inside, area, netArea, labelPoint, move, direction, setLength, lineNodes, snap, wallBlocks, clean, sample };
})();
if (typeof module !== 'undefined') module.exports = Plan;
