{
  const $ = id => document.getElementById(id);
  const metres = (mm, digits = 2) => (mm / 1000).toLocaleString('id-ID', { minimumFractionDigits: digits, maximumFractionDigits: 3 });
  // "3,25" or "3.25" metres to mm, or null
  const readMetres = s => { const v = Number(s.trim().replace(',', '.')); return s.trim() && Number.isFinite(v) ? Math.round(v * 1000) : null; };
  const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch { /* only a convenience */ } } };
  const canvas = $('sheet'), ctx = canvas.getContext('2d'), wide = matchMedia('(min-width:900px)');
  const INK = '#24282d', BLUE = '#1c49d1', RED = '#c92f1c';

  let plan, id, saved = false;                 // saved: this plan has a row in the store
  let past = [], ahead = [], now = '';         // undo, redo and current state as JSON
  let tool = 'select', sel = null, hover = null, act = null;
  let view = { x: 0, y: 0, s: 0.05 }, W = 0, H = 0, frame = 0, mode = '2d', view3d = null, cut = 'auto', real = false, cur = 0;
  const floor = () => plan.floors[cur];
  const show3d = () => view3d?.build(plan, cur);
  const itemById = k => floor().items.find(t => t.id === k);
  const others = o => floor().openings.filter(k => k.wall === o.wall && k.id !== o.id);

  // ---------- plan changes ----------
  function open(next, nextId, isSaved) {
    plan = next; id = nextId; saved = isSaved;
    past = []; ahead = []; now = JSON.stringify(plan);
    sel = null; act = null; cur = 0;
    if (isSaved) store.set('denah:last', id);
    refresh(); fit(); show3d(); view3d?.fit();
  }
  function commit() {
    if (floor().walls.length > Plan.MAX_WALLS) { restore(now); return toast(`Paling banyak ${Plan.MAX_WALLS} dinding per lantai.`); }
    const lost = Plan.normalize(plan, floor()), next = JSON.stringify(plan);
    if (next !== now) {
      past.push(now); if (past.length > 100) past.shift();
      ahead = []; now = next;
      keep();
    }
    if (lost) toast(`${lost} pintu/jendela dihapus karena dindingnya terlalu pendek. Tekan Urung untuk membatalkan.`);
    refresh(); show3d();
  }
  function keep() { saved = true; store.set('denah:last', id); Store.put(id, plan); }
  function restore(json) { plan = JSON.parse(json); cur = Math.min(cur, plan.floors.length - 1); checkSel(); }
  function step(from, to) {
    if (!from.length || act) return;
    to.push(now); now = from.pop(); restore(now); keep();
    refresh(); show3d();
  }
  function checkSel() {
    const f = floor();
    if (sel && sel.kind !== 'floor' && !(sel.kind === 'item' ? itemById(sel.id) : sel.kind === 'wall' ? Plan.wallById(f, sel.id) : sel.kind === 'node' ? f.nodes[sel.id] : sel.kind === 'opening' ? f.openings.some(o => o.id === sel.id) : Plan.roomViews(f).rooms.some(r => r.i === sel.id))) sel = null;
  }
  function removeSel() {
    const f = floor();
    if (sel?.kind === 'wall') f.walls = f.walls.filter(w => w.id !== sel.id);
    else if (sel?.kind === 'opening') f.openings = f.openings.filter(o => o.id !== sel.id);
    else if (sel?.kind === 'item') f.items = f.items.filter(t => t.id !== sel.id);
    else return;
    if (sel.kind === 'wall') f.openings = f.openings.filter(o => o.wall !== sel.id);
    sel = null; commit();
  }

  // ---------- 2D drawing ----------
  const toMm = (x, y) => ({ x: (x - view.x) / view.s, y: (y - view.y) / view.s });
  const paint = () => { frame ||= requestAnimationFrame(() => { frame = 0; draw(); }); };

  function fit() {
    const pts = Object.values(floor().nodes);
    if (!W) return;
    const xs = pts.length ? pts.map(p => p.x) : [0, 8000], ys = pts.length ? pts.map(p => p.y) : [0, 8000];
    const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    // Leave room for the overall sizes at the left, the hint on top and the buttons at the right.
    view.s = Plan.clamp(Math.min((W - 120) / (x1 - x0 || 1000), (H - 150) / (y1 - y0 || 1000)), 0.004, 0.4);
    view.x = (W - 8) / 2 - (x0 + x1) / 2 * view.s; view.y = (H + 60) / 2 - (y0 + y1) / 2 * view.s;
    paint();
  }
  function zoomAt(x, y, k) {
    const s = Plan.clamp(view.s * k, 0.004, 0.6);
    view.x = x - (x - view.x) * s / view.s; view.y = y - (y - view.y) * s / view.s; view.s = s;
    paint();
  }

  function text(c, s, x, y, { size = 14, weight = 600, color = INK, back = '' } = {}) {
    c.font = `${weight} ${size}px Barlow, system-ui, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
    if (back) { const w = c.measureText(s).width + 10; c.fillStyle = back; c.beginPath(); c.roundRect(x - w / 2, y - size * 0.75, w, size * 1.5, 4); c.fill(); }
    c.fillStyle = color; c.fillText(s, x, y);
  }
  function sizeText(c, p, q, s, off, color = INK) {
    const a = { x: p.x * s, y: p.y * s }, b = { x: q.x * s, y: q.y * s }, L = Math.hypot(b.x - a.x, b.y - a.y) || 1;
    let ang = Math.atan2(b.y - a.y, b.x - a.x);
    if (ang > Math.PI / 2 + 0.01 || ang <= -Math.PI / 2 + 0.01) ang += Math.PI;
    c.save(); c.translate((a.x + b.x) / 2, (a.y + b.y) / 2); c.rotate(ang);
    text(c, metres(Plan.dist(p, q)) + ' m', 0, off, { size: 15, weight: 700, color: '#fff', back: color });
    c.restore();
    return L;
  }

  // Everything on the sheet, in pixels at scale s with the origin already moved.
  function scene(c, s, box) {
    const f = floor(), t = Math.max(plan.thick * s, 2), { rooms } = Plan.roomViews(f);
    const step = s > 0.03 ? 500 : 1000;
    for (const [every, color] of [[step, '#dfe7f3'], [5000, '#b4c6e6']]) {
      c.strokeStyle = color; c.lineWidth = 1; c.beginPath();
      for (let x = Math.ceil(box.x0 / every) * every; x < box.x1; x += every) { c.moveTo(x * s, box.y0 * s); c.lineTo(x * s, box.y1 * s); }
      for (let y = Math.ceil(box.y0 / every) * every; y < box.y1; y += every) { c.moveTo(box.x0 * s, y * s); c.lineTo(box.x1 * s, y * s); }
      c.stroke();
    }
    for (const r of rooms) {
      c.beginPath();
      for (const loop of [r.poly, ...r.holes]) { loop.forEach((p, i) => c[i ? 'lineTo' : 'moveTo'](p.x * s, p.y * s)); c.closePath(); }
      c.fillStyle = Plan.COLORS[r.info.color]; c.fill('evenodd');
      if (sel?.kind === 'room' && sel.id === r.i) { c.strokeStyle = BLUE; c.lineWidth = t + 8; c.stroke(); }
    }
    if (cur) { // the floor below, faint, as a guide; and the stairwells it cuts here
      const g = plan.floors[cur - 1];
      c.strokeStyle = '#24282d30'; c.lineWidth = t; c.beginPath();
      for (const w of g.walls) { const [p, q] = Plan.ends(g, w); c.moveTo(p.x * s, p.y * s); c.lineTo(q.x * s, q.y * s); }
      c.stroke();
      for (const it of g.items) if (it.type === 'stairs') {
        const k = Plan.corners(it).map(p => [p.x * s, p.y * s]);
        c.beginPath(); k.forEach(p => c.lineTo(...p)); c.closePath(); c.fillStyle = '#ffffffd0'; c.fill();
        c.moveTo(...k[0]); c.lineTo(...k[2]); c.moveTo(...k[1]); c.lineTo(...k[3]);
        c.setLineDash([6, 5]); c.strokeStyle = INK; c.lineWidth = 1.5; c.stroke(); c.setLineDash([]);
      }
    }
    for (const it of [...f.items].sort((a, b) => Items.catalog[a.type].h - Items.catalog[b.type].h)) goods(c, s, it, sel?.kind === 'item' && sel.id === it.id);
    for (const w of [...f.walls].sort((a, b) => (a.id === sel?.id) - (b.id === sel?.id))) {
      const [p, q] = Plan.ends(f, w);
      c.strokeStyle = sel?.kind === 'wall' && sel.id === w.id ? BLUE : INK;
      c.lineWidth = t; c.lineCap = Math.abs(p.x - q.x) < 1 || Math.abs(p.y - q.y) < 1 ? 'square' : 'round';
      c.beginPath(); c.moveTo(p.x * s, p.y * s); c.lineTo(q.x * s, q.y * s); c.stroke();
    }
    c.lineCap = 'butt';
    for (const o of f.openings) opening(c, s, t, f, o, sel?.kind === 'opening' && sel.id === o.id ? BLUE : INK);
    for (const nid in f.nodes) if (Plan.degree(f, nid) === 1) {
      const n = f.nodes[nid];
      c.beginPath(); c.arc(n.x * s, n.y * s, Math.max(t * 0.8, 7), 0, 7); c.fillStyle = '#fff'; c.fill(); c.strokeStyle = RED; c.lineWidth = 3; c.stroke();
    }
    return rooms;
  }
  // Furniture from above: the same parts as in 3D, lowest first.
  function goods(c, s, it, on) {
    c.save(); c.translate(it.x * s, it.y * s); c.rotate(it.rot * Math.PI / 180);
    c.globalAlpha = it.type === 'tree' && !on ? 0.75 : 1;
    c.strokeStyle = '#24282d70'; c.lineWidth = 0.8;
    for (const [shape, role, x0, x1, y0, y1, z0, z1] of Items.parts(it, Plan.rise(plan)).sort((a, b) => a[5] - b[5])) {
      const w = (x1 - x0) * s, d = (z1 - z0) * s;
      if (w < 1.5 || d < 1.5) continue;
      c.beginPath();
      if (shape === 'c' || shape === 'o') c.ellipse((x0 + x1) / 2 * s, (z0 + z1) / 2 * s, w / 2, d / 2, 0, 0, 7);
      else c.roundRect(x0 * s, z0 * s, w, d, shape === 'r' ? Math.min(w, d, 200 * s) * 0.25 : 0);
      c.fillStyle = Items.tint(role, it.color); c.fill(); c.stroke();
    }
    if (it.type === 'stairs') { // arrow points up the stairs
      const y = it.d * s * 0.36, a = Math.min(it.w * s * 0.2, 9);
      c.beginPath(); c.moveTo(0, y); c.lineTo(0, -y); c.moveTo(-a, -y + a); c.lineTo(0, -y); c.lineTo(a, -y + a); c.strokeStyle = INK; c.lineWidth = 2; c.stroke();
    }
    c.globalAlpha = 1;
    if (on) { c.strokeStyle = BLUE; c.lineWidth = 3; c.strokeRect(-it.w * s / 2 - 3, -it.d * s / 2 - 3, it.w * s + 6, it.d * s + 6); }
    c.restore();
  }
  function opening(c, s, t, f, o, color) {
    const w = Plan.wallById(f, o.wall);
    if (!w) return;
    const [p, q] = Plan.ends(f, w), h = o.w * s / 2;
    c.save(); c.translate(p.x * s, p.y * s); c.rotate(Math.atan2(q.y - p.y, q.x - p.x)); c.translate(o.pos * s, 0);
    c.fillStyle = '#fff'; c.fillRect(-h, -t / 2 - 0.5, 2 * h, t + 1);
    c.strokeStyle = color; c.lineWidth = color === BLUE ? 3 : 1.75;
    c.beginPath();
    if (o.type === 'window') { c.rect(-h, -t / 2, 2 * h, t); c.moveTo(-h, 0); c.lineTo(h, 0); }
    else {
      const e = o.flip & 1 ? 1 : -1, d = o.flip & 2 ? -1 : 1, y = d * t / 2;
      c.moveTo(e * h, y); c.lineTo(e * h, y + d * 2 * h);
      c.arc(e * h, y, 2 * h, d * Math.PI / 2, e > 0 ? Math.PI * d : 0, (e > 0) !== (d > 0));
    }
    c.stroke(); c.restore();
  }

  function draw() {
    if (!W) return;
    const r = canvas.width / W, f = floor(), s = view.s;
    const box = (x0, y0, x1, y1) => ({ x0: (x0 - view.x) / s, y0: (y0 - view.y) / s, x1: (x1 - view.x) / s, y1: (y1 - view.y) / s });
    ctx.setTransform(r, 0, 0, r, 0, 0);
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H);
    ctx.translate(view.x, view.y);
    const rooms = scene(ctx, s, box(0, 0, W, H));
    for (const m of rooms) {
      const p = m.info, xs = m.poly.map(k => k.x), space = (Math.max(...xs) - Math.min(...xs)) * s - 12;
      ctx.font = '600 14px Barlow, system-ui, sans-serif';
      const lines = [];
      for (const word of m.info.name.split(/\s+/)) {
        const last = lines.at(-1);
        if (last && ctx.measureText(last + ' ' + word).width < space) lines[lines.length - 1] += ' ' + word; else lines.push(word);
      }
      if (lines.some(l => ctx.measureText(l).width > space + 8)) continue;
      lines.push((Plan.netArea(m, plan.thick)).toLocaleString('id-ID', { maximumFractionDigits: 1 }) + ' m²');
      const back = f.items.length ? '#ffffffd9' : '';
      lines.forEach((l, i) => text(ctx, l, p.x * s, p.y * s + (i - (lines.length - 1) / 2) * 18, i === lines.length - 1 ? { size: 14, weight: 500, back } : { back }));
    }
    const pts = Object.values(f.nodes);
    if (pts.length > 1) {
      const xs = pts.map(p => p.x), ys = pts.map(p => p.y), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
      const gap = 22 / s + plan.thick;
      ctx.strokeStyle = INK; ctx.lineWidth = 1;
      if (x1 > x0) dim(x0, y0 - gap, x1, y0 - gap);
      if (y1 > y0) dim(x0 - gap, y1, x0 - gap, y0);
    }
    function dim(xa, ya, xb, yb) {
      const v = xa === xb;
      ctx.beginPath(); ctx.moveTo(xa * s, ya * s); ctx.lineTo(xb * s, yb * s);
      for (const [x, y] of [[xa, ya], [xb, yb]]) { ctx.moveTo(x * s - 5, y * s + 5); ctx.lineTo(x * s + 5, y * s - 5); }
      ctx.stroke();
      ctx.save(); ctx.translate((xa + xb) / 2 * s, (ya + yb) / 2 * s); if (v) ctx.rotate(-Math.PI / 2);
      text(ctx, metres(v ? Math.abs(ya - yb) : Math.abs(xb - xa)) + ' m', 0, 0, { size: 14, weight: 700, back: '#fff' }); ctx.restore();
    }
    overlay(ctx, s, true);
    if (act?.touch && act.moved && act.point) lens(r);
  }
  // Handles, the wall being drawn and the landing point; also shown inside the lens.
  function overlay(c, s, sizes) {
    const f = floor(), dot = (p, k, fill, line) => { c.beginPath(); c.arc(p.x * s, p.y * s, k, 0, 7); c.fillStyle = fill; c.fill(); c.strokeStyle = line; c.lineWidth = 3; c.stroke(); };
    for (const n of (act?.point || hover)?.align || []) {
      const q = act?.point || hover;
      c.strokeStyle = BLUE; c.lineWidth = 1.5; c.setLineDash([6, 5]); c.beginPath(); c.moveTo(n.x * s, n.y * s); c.lineTo(q.x * s, q.y * s); c.stroke(); c.setLineDash([]);
    }
    const w = sel?.kind === 'wall' && Plan.wallById(f, sel.id);
    if (w) {
      const [p, q] = Plan.ends(f, w);
      if (sizes) sizeText(c, p, q, s, -24, BLUE);
      c.fillStyle = BLUE; c.fillRect(p.x * s - 8, p.y * s - 8, 16, 16);
      dot(q, 9, '#fff', BLUE);
    }
    if (sel?.kind === 'node') {
      dot(f.nodes[sel.id], 10, '#fff', BLUE);
      if (sizes && act?.type === 'node') for (const k of f.walls) if (k.a === sel.id || k.b === sel.id) sizeText(c, ...Plan.ends(f, k), s, -20, BLUE);
    }
    if (act?.type === 'wall' && act.point) {
      const p = act.from, q = act.point;
      c.strokeStyle = BLUE; c.lineWidth = Math.max(plan.thick * s, 3); c.lineCap = 'round'; c.beginPath(); c.moveTo(p.x * s, p.y * s); c.lineTo(q.x * s, q.y * s); c.stroke(); c.lineCap = 'butt';
      if (sizes && Plan.dist(p, q) >= Plan.GRID) sizeText(c, p, q, s, -26, BLUE);
      dot(p, 6, '#fff', BLUE); dot(q, 8, q.on === 'node' || q.on === 'wall' ? BLUE : '#fff', BLUE);
    } else if (hover) dot(hover, 6, hover.on === 'node' || hover.on === 'wall' ? BLUE : '#fff', BLUE);
    if (act?.ghost) opening(c, s, Math.max(plan.thick * s, 2), f, act.ghost, BLUE);
  }
  function lens(r) {
    const R = 58, k = view.s * 2, p = act.point;
    let x = act.x, y = act.y - 112;
    if (y < R + 6) { y = Math.max(R + 6, act.y - 30); x += act.x > W / 2 ? -118 : 118; }
    x = Plan.clamp(x, R + 6, W - R - 6);
    ctx.setTransform(r, 0, 0, r, 0, 0); ctx.save();
    ctx.beginPath(); ctx.arc(x, y, R, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); ctx.clip();
    ctx.translate(x - p.x * k, y - p.y * k);
    const half = R / k;
    scene(ctx, k, { x0: p.x - half, x1: p.x + half, y0: p.y - half, y1: p.y + half });
    overlay(ctx, k, false);
    ctx.restore();
    ctx.beginPath(); ctx.arc(x, y, R, 0, 7); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
  }

  // ---------- touch and mouse ----------
  const fingers = new Map();
  const reach = touch => (touch ? 24 : 14) / view.s;

  function hit(p, touch) {
    const f = floor(), r = reach(touch);
    if (sel?.kind === 'wall') { const w = Plan.wallById(f, sel.id); for (const n of [w.b, w.a]) if (Plan.dist(p, f.nodes[n]) < r) return { kind: 'node', id: n }; }
    let best = null, d = r;
    for (const o of f.openings) {
      const w = Plan.wallById(f, o.wall), s = Plan.project(p, ...Plan.ends(f, w)), k = Math.max(s.d, Math.abs(s.along - o.pos) - o.w / 2);
      if (k < d) { d = k; best = { kind: 'opening', id: o.id }; }
    }
    if (best) return best;
    const goods = f.items.filter(it => Plan.onItem(it, p)).sort((a, b) => (a.type === 'rug') - (b.type === 'rug') || a.w * a.d - b.w * b.d)[0];
    // Furniture stands against walls, so there a wall only wins when it is really touched.
    if (goods) { const onWall = goods.type !== 'rug' && f.walls.some(w => Plan.project(p, ...Plan.ends(f, w)).d < plan.thick / 2); if (!onWall) return { kind: 'item', id: goods.id }; }
    d = r * 0.75;
    for (const n in f.nodes) { const k = Plan.dist(p, f.nodes[n]); if (k < d) { d = k; best = { kind: 'node', id: n }; } }
    if (best) return best;
    d = r;
    for (const w of f.walls) { const k = Plan.project(p, ...Plan.ends(f, w)).d; if (k < d) { d = k; best = { kind: 'wall', id: w.id }; } }
    if (best) return best;
    const room = Plan.roomViews(f).rooms.filter(m => Plan.inside(p, m.poly)).sort((a, b) => a.area - b.area)[0];
    return room ? { kind: 'room', id: room.i } : null;
  }
  const same = (a, b) => a && b && a.kind === b.kind && a.id === b.id;

  function ghostAt(p, touch) {
    const f = floor(), size = Plan.DEFAULTS[tool];
    let near = null;
    for (const w of f.walls) { const s = Plan.project(p, ...Plan.ends(f, w)); if (s.d < reach(touch) * 1.6 && (!near || s.d < near.s.d)) near = { w, s }; }
    if (!near) return null;
    const { w, s } = near, blocks = f.openings.filter(o => o.wall === w.id);
    const width = Math.min(size.w, s.L - 200), want = Math.abs(s.along - s.L / 2) < 150 ? s.L / 2 : Math.round(s.along / Plan.GRID) * Plan.GRID;
    const pos = width < 400 ? null : Plan.fitOpening(s.L, blocks, want, width);
    return pos === null ? null : { id: Plan.uid(), wall: w.id, type: tool, ...size, w: Math.round(width), h: Math.min(size.h, plan.height - size.sill), pos, flip: 0 };
  }

  // Without this Chrome treats a quick stroke as a fling and swallows the next tap on a button.
  canvas.addEventListener('touchstart', e => e.preventDefault(), { passive: false });
  canvas.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' && e.button > 1) return;
    canvas.focus({ preventScroll: true }); // also saves a size still being typed
    canvas.setPointerCapture(e.pointerId);
    fingers.set(e.pointerId, { x: e.offsetX, y: e.offsetY });
    hover = null;
    if (fingers.size > 1) { cancel(); act = { type: 'pinch' }; return; }
    const p = toMm(e.offsetX, e.offsetY), touch = e.pointerType !== 'mouse', f = floor();
    act = { type: 'pan', x: e.offsetX, y: e.offsetY, x0: e.offsetX, y0: e.offsetY, touch, base: null };
    if (e.button === 1) return;
    if (tool === 'wall') Object.assign(act, { type: 'wall', from: Plan.snap(f, p, reach(touch)) });
    else if (tool === 'door' || tool === 'window') Object.assign(act, { type: 'place', ghost: ghostAt(p, touch) });
    else {
      const h = hit(p, touch), handle = sel?.kind === 'wall' && h?.kind === 'node' && [Plan.wallById(f, sel.id).a, Plan.wallById(f, sel.id).b].includes(h.id);
      act.hit = h;
      // Only something already selected moves, so panning never shifts a wall by accident.
      if ((same(h, sel) || handle) && h.kind !== 'room') {
        act.type = h.kind === 'wall' ? 'line' : h.kind;
        act.base = JSON.stringify(plan); act.start = p; act.id = h.id;
        if (h.kind === 'item') { const it = itemById(h.id); act.dx = it.x - p.x; act.dy = it.y - p.y; }
      }
    }
    paint();
  });

  canvas.addEventListener('pointermove', e => {
    const old = fingers.get(e.pointerId);
    if (!old) {
      if (tool === 'wall' && e.pointerType === 'mouse') { hover = Plan.snap(floor(), toMm(e.offsetX, e.offsetY), reach(false)); paint(); }
      return;
    }
    const cur = { x: e.offsetX, y: e.offsetY };
    if (act?.type === 'pinch') {
      const other = [...fingers].find(([k]) => k !== e.pointerId)?.[1];
      fingers.set(e.pointerId, cur);
      if (!other) return;
      view.x += (cur.x - old.x) / 2; view.y += (cur.y - old.y) / 2;
      zoomAt((cur.x + other.x) / 2, (cur.y + other.y) / 2, Math.hypot(cur.x - other.x, cur.y - other.y) / (Math.hypot(old.x - other.x, old.y - other.y) || 1));
      return;
    }
    fingers.set(e.pointerId, cur);
    if (!act) return;
    if (!act.moved && Math.hypot(cur.x - act.x0, cur.y - act.y0) < (act.touch ? 8 : 4)) return;
    act.moved = true; act.x = cur.x; act.y = cur.y;
    const p = toMm(cur.x, cur.y), r = reach(act.touch);
    if (act.type === 'pan') { view.x += cur.x - old.x; view.y += cur.y - old.y; }
    else if (act.type === 'wall') act.point = Plan.snap(floor(), p, r, act.from);
    else if (act.type === 'place') { act.ghost = ghostAt(p, act.touch); act.point = p; }
    else drag(p, r);
    paint();
  });

  function drag(p, r) {
    plan = JSON.parse(act.base);
    const f = floor();
    if (act.type === 'node') {
      sel = { kind: 'node', id: act.id };
      const q = Plan.snap(f, p, r, null, [act.id]), n = f.nodes[act.id];
      Plan.move(f, [act.id], q.x - n.x, q.y - n.y); act.point = q;
    } else if (act.type === 'line') {
      const w = Plan.wallById(f, act.id), d = Plan.direction(f, w), n = { x: -d.y, y: d.x }, [a] = Plan.ends(f, w), g = Plan.GRID;
      const at = a.x * n.x + a.y * n.y, by = Math.round((at + (p.x - act.start.x) * n.x + (p.y - act.start.y) * n.y) / g) * g - at;
      Plan.move(f, Plan.lineNodes(f, w), n.x * by, n.y * by); act.point = p;
    } else if (act.type === 'item') Plan.placeItem(plan, f, itemById(act.id), { x: p.x + act.dx, y: p.y + act.dy });
    else {
      const o = f.openings.find(k => k.id === act.id), s = Plan.project(p, ...Plan.ends(f, Plan.wallById(f, o.wall)));
      const pos = Plan.fitOpening(s.L, others(o), Math.round(s.along / Plan.GRID) * Plan.GRID, o.w);
      if (pos !== null) o.pos = pos;
      act.point = p;
    }
  }
  function cancel() { if (act?.base && act.moved) restore(act.base); act = null; paint(); }

  function up(e) {
    if (!fingers.delete(e.pointerId)) return;
    const a = act;
    if (a?.type === 'pinch') { if (!fingers.size) act = null; return; }
    act = null;
    if (!a) return;
    if (a.type === 'wall') {
      if (a.moved && a.point && Plan.dist(a.from, a.point) >= Plan.GRID) {
        const f = floor();
        f.walls.push({ id: Plan.uid(), a: Plan.addNode(f, a.from), b: Plan.addNode(f, a.point) });
        commit();
      } else toast('Tahan lalu geser untuk menarik dinding.');
    } else if (a.type === 'place') {
      if (a.ghost) { floor().openings.push(a.ghost); setTool('select'); sel = { kind: 'opening', id: a.ghost.id }; commit(); }
      else toast(floor().walls.length ? 'Tidak ada dinding yang cukup panjang di situ. Ketuk tepat di dinding.' : 'Buat dinding dulu, baru pasang pintu atau jendela.');
    } else if (a.base && a.moved) commit();
    else if (!a.moved && (tool === 'select' || tool === 'item')) pick(a.hit);
    paint();
  }
  function pick(h) { if (tool !== 'select') setTool('select'); sel = h; refresh(); }
  canvas.addEventListener('pointerup', up);
  canvas.addEventListener('pointercancel', e => { fingers.delete(e.pointerId); if (act?.type !== 'pinch' || !fingers.size) cancel(); });
  canvas.addEventListener('pointerleave', () => { hover = null; paint(); });
  canvas.addEventListener('wheel', e => { e.preventDefault(); zoomAt(e.offsetX, e.offsetY, Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0015))); }, { passive: false });

  addEventListener('keydown', e => {
    if (e.target.matches('input,textarea') || $('book').open) return;
    const key = e.key.toLowerCase();
    if ((e.ctrlKey || e.metaKey) && (key === 'z' || key === 'y')) { e.preventDefault(); key === 'y' || e.shiftKey ? step(ahead, past) : step(past, ahead); return; }
    if (key === 'r' && sel?.kind === 'item') return turnItem();
    if ((mode !== '2d' && e.target.closest('#solid') || mode === '3d') && key.startsWith('arrow')) {
      const go = { arrowleft: [-0.2, 0], arrowright: [0.2, 0], arrowup: [0, 0.12], arrowdown: [0, -0.12] }[key];
      e.preventDefault(); view3d?.turn(...go);
      return;
    }
    if (key === 'escape') { cancel(); sel = null; setTool('select'); return; }
    if ((key === 'delete' || key === 'backspace') && !e.target.closest('dialog')) { e.preventDefault(); return removeSel(); }
    const go = { arrowleft: [-1, 0], arrowright: [1, 0], arrowup: [0, -1], arrowdown: [0, 1] }[key];
    if (!go || !sel || e.target !== canvas) return;
    e.preventDefault();
    const f = floor(), g = Plan.GRID;
    if (sel.kind === 'node') Plan.move(f, [sel.id], go[0] * g, go[1] * g);
    else if (sel.kind === 'item') { const it = itemById(sel.id); it.x += go[0] * 50; it.y += go[1] * 50; }
    else if (sel.kind === 'wall') { const w = Plan.wallById(f, sel.id), d = Plan.direction(f, w), n = { x: -d.y, y: d.x }, by = Math.round(go[0] * n.x + go[1] * n.y) * g; Plan.move(f, Plan.lineNodes(f, w), n.x * by, n.y * by); }
    else if (sel.kind === 'opening') { const o = f.openings.find(k => k.id === sel.id), w = Plan.wallById(f, o.wall), d = Plan.direction(f, w), pos = Plan.fitOpening(Plan.wallLen(f, w), others(o), o.pos + Math.round(go[0] * d.x + go[1] * d.y) * g, o.w); if (pos !== null) o.pos = pos; }
    commit();
  });

  // ---------- panel for the selected thing ----------
  function el(tag, props = {}, ...kids) {
    const n = document.createElement(tag);
    for (const k in props) k in n ? n[k] = props[k] : n.setAttribute(k, props[k]);
    n.append(...kids);
    return n;
  }
  function sizeField(key, label, mm, lo, hi, apply) {
    const input = el('input', { id: 'f-' + key, inputMode: 'decimal', autocomplete: 'off', value: metres(mm) });
    input.onfocus = () => input.select();
    input.onchange = () => {
      const v = readMetres(input.value);
      if (v === null || v < lo || v > hi) { toast(`${label}: isi antara ${metres(lo)} dan ${metres(hi)} m.`); input.value = metres(mm); return; }
      if (v !== mm) apply(v);
    };
    return el('label', {}, label + ' (m)', input);
  }
  const swatches = (key, label, colors, names, now, set) => el('div', { className: 'sw', role: 'group', 'aria-label': label }, el('span', {}, label), ...colors.map((c, i) => {
    const b = el('button', { type: 'button', id: `f-${key}${i}`, 'aria-label': names[i], 'aria-pressed': String(i === now), onclick() { set(i); commit(); } });
    b.style.setProperty('--c', c);
    return b;
  }));
  function turnItem() { const it = itemById(sel.id); it.rot = (Math.round(it.rot / 45) * 45 + 45) % 360; commit(); }

  // The furniture list: a tap puts the item in the middle of the view, selected and ready to drag.
  let group = 'Kamar';
  function addItem(type) {
    const f = floor(), at = mode === '3d' && view3d ? view3d.centre() : toMm(W / 2, H / 2);
    if (f.items.length >= Plan.MAX_ITEMS) return toast(`Paling banyak ${Plan.MAX_ITEMS} barang per lantai.`);
    while (f.items.some(t => Plan.dist(t, at) < 250)) { at.x += 300; at.y += 300; }
    const it = Plan.newItem(type, Math.round(at.x / 50) * 50, Math.round(at.y / 50) * 50);
    f.items.push(it); setTool('select'); sel = { kind: 'item', id: it.id }; commit();
    toast(type === 'stairs' ? 'Geser tangga ke tempatnya. Lantai di atasnya otomatis berlubang.' : 'Geser barang ini ke tempatnya.');
  }
  function catalogue(box) {
    const groups = [...new Set(Object.values(Items.catalog).map(k => k.group))];
    box.append(el('h2', {}, 'Barang', el('button', { type: 'button', id: 'f-done', onclick() { setTool('select'); } }, 'Tutup')),
      el('div', { className: 'tabs', role: 'group', 'aria-label': 'Kelompok barang' }, ...groups.map((g, i) => el('button', { type: 'button', id: 'f-g' + i, 'aria-pressed': String(g === group), onclick() { group = g; panel(); } }, g))),
      el('div', { className: 'goods' }, ...Object.entries(Items.catalog).filter(([, k]) => k.group === group).map(([type, k]) => {
        const c = el('canvas', { width: 160, height: 120 });
        Items.picture(c, type);
        return el('button', { type: 'button', id: 'f-i-' + type, onclick() { addItem(type); } }, c, k.name);
      })));
  }
  function panel() {
    const box = $('panel'), f = floor(), focus = document.activeElement?.closest('#panel') && document.activeElement.id;
    box.replaceChildren(); box.hidden = !sel && tool !== 'item'; document.body.classList.toggle('busy', !box.hidden);
    if (tool === 'item') { catalogue(box); if (focus) $(focus)?.focus(); return; }
    if (!sel) return;
    const title = s => el('h2', {}, s, el('button', { type: 'button', id: 'f-done', onclick() { sel = null; refresh(); } }, 'Selesai'));
    const del = el('button', { type: 'button', className: 'del', id: 'f-del', onclick: removeSel }, 'Hapus');
    if (sel.kind === 'item') {
      const it = itemById(sel.id), k = Items.catalog[it.type];
      box.append(title(k.name),
        sizeField('iw', 'Lebar', it.w, 200, 8000, v => { it.w = v; commit(); }),
        sizeField('id', 'Panjang', it.d, 200, 8000, v => { it.d = v; commit(); }),
        el('button', { type: 'button', id: 'f-rot', onclick: turnItem }, 'Putar'), del);
      if (k.parts(k.w, k.d, k.h).some(p => p[1] === 'main')) box.append(swatches('ic', 'Warna', Items.PAINT, Items.PAINT_NAMES, it.color, i => { it.color = i; }));
    } else if (sel.kind === 'floor') {
      const many = plan.floors.length > 1;
      box.append(title(`Lantai ${cur + 1} dari ${plan.floors.length}`), el('button', { type: 'button', id: 'f-add', onclick: addFloor }, 'Tambah lantai di atas'));
      if (many) {
        const b = el('button', { type: 'button', className: 'del', id: 'f-drop' }, 'Hapus lantai ini');
        b.onclick = () => { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Yakin hapus?'; return; } plan.floors.splice(cur, 1); cur = Math.max(0, cur - 1); sel = null; commit(); toast('Lantai dihapus. Tekan Urung untuk mengembalikan.'); };
        box.append(b);
      }
    } else if (sel.kind === 'wall') {
      const w = Plan.wallById(f, sel.id);
      box.append(title('Dinding'),
        sizeField('len', 'Panjang', Plan.wallLen(f, w), 200, 100000, v => { Plan.setLength(f, w, v); commit(); }),
        el('button', { type: 'button', id: 'f-turn', onclick() { Plan.flipWall(f, w); commit(); } }, 'Tukar ujung'), del,
        el('p', {}, `Ujung kotak diam, ujung bulat bergeser. Diukur dari tengah ke tengah dinding: ukuran dalam ditambah ${metres(plan.thick)} m.`));
    } else if (sel.kind === 'opening') {
      const o = f.openings.find(k => k.id === sel.id), L = Plan.wallLen(f, Plan.wallById(f, o.wall)), door = o.type === 'door';
      box.append(title(door ? 'Pintu' : 'Jendela'),
        sizeField('w', 'Lebar', o.w, 400, 6000, v => {
          const pos = Plan.fitOpening(L, others(o), o.pos, v);
          if (pos === null) { toast('Dindingnya tidak cukup panjang untuk lebar itu.'); return panel(); }
          o.w = v; o.pos = pos; commit();
        }),
        sizeField('h', 'Tinggi', o.h, 400, plan.height - o.sill, v => { o.h = v; commit(); }));
      if (door) box.append(el('button', { type: 'button', id: 'f-flip', onclick() { o.flip = (o.flip + 1) % 4; commit(); } }, 'Balik arah'));
      else box.append(sizeField('sill', 'Dari lantai', o.sill, 0, plan.height - o.h, v => { o.sill = v; commit(); }));
      box.append(del);
    } else if (sel.kind === 'room') {
      const r = Plan.roomViews(f).rooms.find(k => k.i === sel.id), info = f.rooms[sel.id];
      const name = el('input', { id: 'f-name', maxLength: 60, autocomplete: 'off', value: info.name });
      name.onchange = () => { info.name = name.value.trim() || info.name; commit(); };
      const wide = el('label', {}, 'Nama', name); wide.className = 'wide';
      const names = ['Jingga', 'Biru', 'Kuning', 'Ungu', 'Merah muda', 'Hijau', 'Abu-abu', 'Toska'];
      box.append(title(`Ruangan, luas bersih ${Plan.netArea(r, plan.thick).toLocaleString('id-ID', { maximumFractionDigits: 2 })} m²`), wide,
        el('label', {}, 'Lantai', el('select', { id: 'f-fin', onchange(e) { info.finish = e.target.selectedIndex; commit(); } }, ...Plan.FINISHES.map((n, i) => el('option', { selected: i === info.finish }, n)))),
        swatches('p', 'Cat dinding', Plan.PAINTS, Plan.PAINT_NAMES, info.paint, i => { info.paint = i; }),
        swatches('c', 'Warna denah', Plan.COLORS, names, info.color, i => { info.color = i; }));
    } else {
      const loose = Plan.degree(f, sel.id) === 1;
      box.append(title('Sudut'), el('p', {}, loose ? 'Ujung ini belum tersambung. Geser sampai menempel ke dinding lain.' : 'Geser sudut ini. Semua dinding yang tersambung ikut bergerak.'));
    }
    if (focus) $(focus)?.focus();
  }
  $('panel').onsubmit = e => { e.preventDefault(); document.activeElement?.blur(); };

  // ---------- floors ----------
  function goFloor(i) { cur = Plan.clamp(i, 0, plan.floors.length - 1); sel = null; act = null; refresh(); show3d(); }
  function addFloor() {
    Plan.addFloor(plan, cur); const stairs = floor().items.some(t => t.type === 'stairs');
    cur++; sel = null; commit();
    toast(`Lantai ${cur + 1} dibuat dari dinding luar lantai di bawahnya.` + (stairs ? '' : ' Pasang tangga di lantai bawah: Barang, Lainnya.'));
  }
  $('up').onclick = () => goFloor(cur + 1); $('down').onclick = () => goFloor(cur - 1);
  $('level').onclick = () => { setTool('select'); sel = { kind: 'floor' }; refresh(); };

  // ---------- screen ----------
  let toastTimer;
  function toast(s) { $('toast').textContent = s; $('toast').hidden = false; clearTimeout(toastTimer); toastTimer = setTimeout(() => { $('toast').hidden = true; }, 5000); }
  function hint() {
    const f = floor(), loose = Object.keys(f.nodes).filter(n => Plan.degree(f, n) === 1).length;
    const say = tool === 'item' ? '' : tool === 'wall' ? 'Tahan dan geser untuk menarik dinding. Dua jari untuk menggeser kertas.'
      : tool !== 'select' ? `Ketuk dinding untuk memasang ${tool === 'door' ? 'pintu' : 'jendela'}.`
        : !f.walls.length ? 'Kertas masih kosong. Pilih Dinding untuk mulai.' : loose || sel ? '' : 'Ketuk dinding, barang, atau ruangan untuk mengubahnya.';
    $('hint').replaceChildren();
    if (say) $('hint').append(el('span', {}, say));
    else if (loose) $('hint').append(el('span', { className: 'bad' }, `${loose} ujung dinding belum tersambung (lingkaran merah).`));
  }
  function refresh() {
    checkSel();
    $('name').textContent = plan.name;
    $('undo').disabled = !past.length; $('redo').disabled = !ahead.length;
    $('level').textContent = `Lantai ${cur + 1}/${plan.floors.length}`; $('up').disabled = cur === plan.floors.length - 1; $('down').disabled = !cur;
    hint(); panel(); paint(); view3d?.select(sel?.kind === 'item' ? sel.id : null);
  }
  const press = (box, attr, v) => box.querySelectorAll('button').forEach(b => { if (b.dataset[attr]) b.setAttribute('aria-pressed', b.dataset[attr] === v); });
  function setTool(t) { tool = t; hover = null; if (t !== 'select') sel = null; press(document.querySelector('nav'), 'tool', t); refresh(); }

  let loading = false;
  async function setMode(m) {
    if (m === 'split' && !wide.matches) m = '2d';
    if (m === '3d') { if (sel?.kind !== 'item' && sel?.kind !== 'room') sel = null; if (tool !== 'item') setTool('select'); }
    mode = m; document.body.dataset.mode = m; press($('modes'), 'mode', m); store.set('denah:mode', m);
    if (m === '2d' || view3d || loading) return;
    loading = true; $('wait').hidden = false; $('wait').textContent = 'Memuat 3D…';
    try {
      view3d = await createView3D($('solid'), {
        tap({ item, x, y }) {
          const room = item === null && Plan.roomViews(floor()).rooms.filter(m => Plan.inside({ x, y }, m.poly)).sort((a, b) => a.area - b.area)[0];
          pick(item !== null ? { kind: 'item', id: item } : room ? { kind: 'room', id: room.i } : null);
        },
        grab: k => !!itemById(k) && (act = { type: '3d' }) && true,
        drag(k, x, y) { const it = itemById(k); Plan.placeItem(plan, floor(), it, { x, y }); paint(); return it; },
        drop() { act = null; commit(); },
      });
      view3d.setMode(cut); view3d.setLook(real); show3d(); $('wait').hidden = true;
      window.denah3d = view3d;
    } catch (err) {
      console.error(err);
      $('wait').replaceChildren('3D tidak bisa dimuat. Periksa koneksi internet. ', el('button', { onclick() { setMode(mode); } }, 'Coba lagi'));
    }
    loading = false;
  }
  $('modes').onclick = e => { const m = e.target.dataset.mode; if (m) setMode(m); };
  wide.addEventListener('change', () => { if (!wide.matches && mode === 'split') setMode('2d'); });
  $('cuts').onclick = e => { if (e.target.dataset.cut) { cut = e.target.dataset.cut; press($('cuts'), 'cut', cut); view3d?.setMode(cut); } };
  $('looks').onclick = e => { if (e.target.dataset.look) { real = e.target.dataset.look === 'real'; press($('looks'), 'look', e.target.dataset.look); store.set('denah:look', e.target.dataset.look); view3d?.setLook(real); } };
  document.querySelector('nav').onclick = e => { const t = e.target.closest('button')?.dataset.tool; if (t) setTool(t); };
  $('undo').onclick = () => step(past, ahead); $('redo').onclick = () => step(ahead, past);
  $('in2').onclick = () => zoomAt(W / 2, H / 2, 1.3); $('out2').onclick = () => zoomAt(W / 2, H / 2, 1 / 1.3); $('fit2').onclick = fit;
  $('left3').onclick = () => view3d?.turn(-Math.PI / 4); $('right3').onclick = () => view3d?.turn(Math.PI / 4); $('top3').onclick = () => view3d?.fit(true);
  $('in3').onclick = () => view3d?.zoom(0.8); $('out3').onclick = () => view3d?.zoom(1.25); $('fit3').onclick = () => view3d?.fit();

  new ResizeObserver(() => {
    const w = canvas.clientWidth, h = canvas.clientHeight, first = !W || Math.abs(w - W) > 1;
    if (!w || !h) return;
    W = w; H = h;
    const r = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(w * r); canvas.height = Math.round(h * r);
    if (first) fit();
    else if (sel?.kind === 'item') { // keep the selected thing above the panel
      const y = Math.max(...Plan.corners(itemById(sel.id)).map(p => p.y)) * view.s + view.y;
      if (y > h - 30 && y < h + 400) view.y -= y - h + 30;
    } else if (sel?.kind === 'wall' || sel?.kind === 'opening') {
      const f = floor(), wall = Plan.wallById(f, sel.kind === 'wall' ? sel.id : f.openings.find(o => o.id === sel.id).wall);
      const y = Math.max(...Plan.ends(f, wall).map(p => p.y)) * view.s + view.y;
      if (y > h - 30 && y < h + 400) view.y -= y - h + 30;
    }
    draw();
  }).observe(canvas);

  // ---------- plans dialog ----------
  const book = $('book');
  function list() {
    const rows = Store.list();
    $('list').replaceChildren(...rows.map(r => {
      const del = el('button', { className: 'del', 'aria-label': 'Hapus ' + r.name }, 'Hapus');
      del.onclick = () => {
        if (!del.dataset.sure) { del.dataset.sure = 1; del.textContent = 'Yakin hapus?'; setTimeout(() => { delete del.dataset.sure; del.textContent = 'Hapus'; }, 4000); return; }
        Store.remove(r.id);
        if (r.id === id) openLatest();
        list(); fields();
      };
      return el('li', {}, el('button', { onclick() { openRow(r.id); book.close(); } }, r.name, el('small', {}, (r.id === id ? 'Sedang dibuka, ' : '') + 'diubah ' + new Date(r.at).toLocaleString('id-ID', { dateStyle: 'medium', timeStyle: 'short' }))), del);
    }));
    if (!rows.length) $('list').append(el('li', {}, el('p', {}, 'Belum ada denah tersimpan. Contoh akan tersimpan begitu Anda mengubahnya.')));
  }
  function fields() { $('p-name').value = plan.name; $('p-height').value = metres(plan.height); $('p-thick').value = metres(plan.thick); }
  function openRow(rowId) {
    try { open(Plan.clean(JSON.parse(Store.body(rowId))), rowId, true); return true; } catch { toast('Denah itu rusak dan tidak bisa dibuka. Datanya tidak diubah.'); return false; }
  }
  function openLatest() { for (const r of Store.list()) if (openRow(r.id)) return; open(Plan.sample(), Plan.uid(), false); }
  $('plans').onclick = () => { list(); fields(); $('data').value = ''; book.showModal(); };
  $('close').onclick = () => book.close();
  book.addEventListener('click', e => { if (e.target === book && e.clientX > book.getBoundingClientRect().right) book.close(); });
  $('p-name').onchange = e => { plan.name = e.target.value.trim().slice(0, 60) || plan.name; commit(); fields(); list(); };
  for (const [key, field, lo, hi, label] of [['height', 'p-height', 2000, 6000, 'Tinggi dinding'], ['thick', 'p-thick', 50, 400, 'Tebal dinding']]) {
    $(field).onchange = e => {
      const v = readMetres(e.target.value);
      if (v === null || v < lo || v > hi) toast(`${label}: isi antara ${metres(lo)} dan ${metres(hi)} m.`);
      else { plan[key] = v; commit(); list(); }
      fields();
    };
  }
  $('new').onclick = () => { open(Plan.emptyPlan('Denah baru'), Plan.uid(), false); keep(); setTool('wall'); setMode('2d'); book.close(); };
  $('example').onclick = () => { open(Plan.sample(), Plan.uid(), false); book.close(); };
  $('example2').onclick = () => { open(Plan.sampleTall(), Plan.uid(), false); book.close(); };
  $('copy').onclick = async () => {
    $('data').value = JSON.stringify(plan);
    try { await navigator.clipboard.writeText($('data').value); toast('Data denah disalin.'); }
    catch { $('data').focus(); $('data').select(); toast('Salin teks yang sudah dipilih di kotak data.'); }
  };
  $('paste').onclick = () => {
    const raw = $('data').value;
    try { if (raw.length > 1e6) throw Error('terlalu besar'); open(Plan.clean(JSON.parse(raw)), Plan.uid(), false); keep(); book.close(); toast('Denah dibuka dari data.'); }
    catch { toast('Teks itu bukan data denah yang utuh. Salin ulang seluruh datanya.'); }
  };

  // ---------- start ----------
  function start(hot) {
    const last = store.get('denah:last');
    if (hot?.plan) { try { open(Plan.clean(hot.plan), hot.id, hot.saved); } catch { /* fall through */ } }
    if (!plan && !(Store.body(last) && openRow(last))) openLatest();
    if (store.get('denah:look') === 'real') { real = true; press($('looks'), 'look', 'real'); }
    setMode(hot?.mode || store.get('denah:mode') || (wide.matches ? 'split' : '2d'));
    Store.connect({
      status(s) { $('saved').textContent = { cloud: 'Tersimpan', saving: 'Menyimpan…', device: 'Tersimpan di perangkat ini saja', none: 'Belum tersimpan: salin datanya' }[s]; },
      ready() { if (!saved && !past.length && Store.list().length) openLatest(); if (book.open) list(); },
      changed(k) { if (k === id && !act) { openRow(k); toast('Diperbarui dari perangkat lain.'); } if (book.open) { list(); fields(); } },
      forked(k, copy) {
        if (k === id) { id = copy; plan.name = (plan.name + ' (salinan)').slice(0, 60); now = JSON.stringify(plan); keep(); refresh(); }
        toast('Denah ini juga diubah di perangkat lain. Versi Anda disimpan sebagai salinan.');
      },
      removed(k) { if (k === id) { saved = false; toast('Denah ini dihapus di perangkat lain. Ubah sesuatu untuk menyimpannya lagi.'); } if (book.open) list(); },
    });
  }
  window.claude?.hot?.snapshot(() => ({ plan, id, saved, mode }));
  window.claude?.hot?.ready ? window.claude.hot.ready(start) : start(window.claude?.hot?.data);
  document.fonts?.ready.then(() => { paint(); if (plan) show3d(); });
}
