// The 3D model. Three.js is only downloaded the first time this view is opened.
// on: tap({item, x, y}), grab(id) -> true if it may be dragged, drag(id, x, y) -> the moved item, drop()
async function createView3D(box, on) {
  const [T, { OrbitControls }, { RoundedBoxGeometry }, { mergeGeometries }] = await Promise.all([import('three'),
    import('three/addons/controls/OrbitControls.js'), import('three/addons/geometries/RoundedBoxGeometry.js'), import('three/addons/utils/BufferGeometryUtils.js')]);
  const renderer = new T.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFSoftShadowMap;
  renderer.shadowMap.autoUpdate = false;
  const dom = renderer.domElement;
  dom.setAttribute('role', 'img');
  dom.setAttribute('aria-label', 'Model 3D rumah');
  // See app.js: stops a quick turn from swallowing the next tap on a button.
  dom.addEventListener('touchstart', e => e.preventDefault(), { passive: false });
  box.prepend(dom);

  const scene = new T.Scene(), sky = new T.HemisphereLight(), sun = new T.DirectionalLight();
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.normalBias = 0.004;
  sun.shadow.bias = -0.0008;
  scene.add(sky, sun, sun.target);
  const camera = new T.PerspectiveCamera(38, 1, 0.1, 2000);

  // ---------- materials: every texture is drawn here, nothing is downloaded ----------
  function texture(size, metres, draw) {
    const c = document.createElement('canvas'); c.width = c.height = size;
    let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647; // same grain every time
    draw(c.getContext('2d'), size, rnd);
    const t = new T.CanvasTexture(c);
    t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.setScalar(1 / metres); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
    return t;
  }
  const speckle = (base, amount, n) => (c, s, rnd) => {
    c.fillStyle = base; c.fillRect(0, 0, s, s);
    for (let i = 0; i < n; i++) { c.fillStyle = `rgba(${rnd() < 0.5 ? '0,0,0' : '255,255,255'},${rnd() * amount})`; const r = 1 + rnd() * 3; c.fillRect(rnd() * s, rnd() * s, r, r); }
  };
  const planks = (h, l) => (c, s, rnd) => {
    const rows = 8, k = s / rows;
    for (let i = 0; i < rows; i++) {
      const cut = rnd() * s;
      for (const [x, w] of [[cut - s, s / 2], [cut - s / 2, s / 2], [cut, s / 2], [cut + s / 2, s / 2]]) {
        // the pieces that wrap round the edge must match, so the tone depends on the piece, not on the draw
        const tone = l + ((i * 37 + (w && Math.round((x - cut + 2 * s) / (s / 2)) % 2) * 53) % 11 - 5) * 0.9;
        c.fillStyle = `hsl(${h} 42% ${tone}%)`; c.fillRect(x, i * k, w, k);
        c.fillStyle = '#0003'; c.fillRect(x, i * k, 1.5, k);
      }
      for (let j = 0; j < 26; j++) { c.fillStyle = `rgba(60,30,10,${0.03 + rnd() * 0.07})`; c.fillRect(0, i * k + rnd() * k, s, 0.6 + rnd()); }
      c.fillStyle = '#0004'; c.fillRect(0, i * k, s, 1.5);
    }
  };
  const tiles = (c, s, rnd) => {
    speckle('#e9e7e1', 0.05, 5000)(c, s, rnd);
    c.fillStyle = '#b5b1a8';
    for (const p of [0, s / 2]) { c.fillRect(p, 0, 3, s); c.fillRect(0, p, s, 3); }
  };
  const paint = (color, o = {}) => new T.MeshStandardMaterial({ color, roughness: 0.92, ...o });
  const grain = texture(256, 1, (c, s, rnd) => { c.fillStyle = '#fff'; c.fillRect(0, 0, s, s); for (let i = 0; i < 70; i++) { c.fillStyle = `rgba(70,35,10,${rnd() * 0.16})`; c.fillRect(0, rnd() * s, s, 1 + rnd() * 3); } });
  const mat = {
    wall: paint('#ffffff'), cut: paint('#4b5057'), top: paint('#efece4'), base: paint('#e2c08d'), roof: paint('#d9583f'), deck: paint('#d9d6cf'), door: paint('#b9773f'),
    glass: paint('#8fc4dd', { transparent: true, opacity: 0.45, roughness: 0.05 }), frame: paint('#4b5057'), pick: new T.LineBasicMaterial({ color: '#1c49d1' }),
    floors: Plan.COLORS.map(c => paint(c)), walls: Plan.PAINTS.map(c => paint(c)), main: Items.PAINT.map(c => paint(c)),
    finish: [null, paint('#fff', { map: texture(512, 1.6, planks(32, 62)), roughness: 0.55 }), paint('#fff', { map: texture(512, 1.6, planks(22, 34)), roughness: 0.5 }),
      paint('#fff', { map: texture(512, 1.2, tiles), roughness: 0.25 }), paint('#fff', { map: texture(512, 2, speckle('#aeaca7', 0.09, 9000)), roughness: 0.8 })],
    grass: paint('#fff', { map: texture(512, 4, speckle('#7fa653', 0.14, 22000)), roughness: 1 }), role: {},
  };
  for (const r in Items.ROLES) mat.role[r] = paint(Items.ROLES[r], r === 'glass' ? { transparent: true, opacity: 0.4, roughness: 0.05 } : r === 'metal' ? { roughness: 0.35, metalness: 0.4 } : r === 'glow' ? { emissive: '#ffdf9a', emissiveIntensity: 0.5 } : {});
  const clear = new Set([mat.glass, mat.role.glass]);

  const LOW = 1000, HALF = Math.tan(19 * Math.PI / 180);
  let tallest = 1, wideNow = 0;
  let real = false, plan = null, cur = 0, model = null, walls = [], labels = [], goods = new Map(), mode = 'auto', frame = 0, size = 10, picked = null, ring = null, ready = false;
  const still = new Map(); // finished floors that are not being edited, by index: {key, group}

  function setLook(on) {
    real = on;
    scene.background = new T.Color(real ? '#b9dcf0' : '#f7dd77');
    scene.fog = real ? new T.Fog('#b9dcf0', 60, 400) : null;
    sky.color.set(real ? '#dcefff' : '#ffffff'); sky.groundColor.set(real ? '#b7a78c' : '#dcdce2'); sky.intensity = real ? 1.5 : 1.75;
    sun.color.set(real ? '#ffe3b5' : '#fffaf0'); sun.intensity = real ? 3.6 : 1.7;
    renderer.toneMapping = real ? T.ACESFilmicToneMapping : T.NoToneMapping; renderer.toneMappingExposure = 1.05;
    for (const m of [mat.door, mat.role.wood, mat.main[7]]) { m.map = real ? grain : null; m.needsUpdate = true; }
    if (plan) { forget(); build(plan, cur); }
  }
  function forget() { for (const s of still.values()) drop(s.group); still.clear(); }

  // ---------- building blocks ----------
  function drop(obj) {
    obj.traverse(o => { if (o.isMesh || o.isLine) o.geometry.dispose(); if (o.isSprite) { o.material.map.dispose(); o.material.dispose(); } });
    obj.removeFromParent();
  }
  // Join all meshes of a group that share a material: far fewer draw calls on a phone.
  function bake(group) {
    group.updateMatrixWorld(true);
    const inv = group.matrixWorld.clone().invert(), sets = new Map();
    group.traverse(o => {
      if (!o.isMesh) return;
      const g = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone();
      g.applyMatrix4(inv.clone().multiply(o.matrixWorld)); g.clearGroups();
      sets.set(o.material, [...(sets.get(o.material) || []), g]);
      o.geometry.dispose();
    });
    group.clear();
    for (const [m, list] of sets) { mesh(mergeGeometries(list), m, group); list.forEach(g => g.dispose()); }
    return group;
  }
  function mesh(geo, material, parent) {
    const m = new T.Mesh(geo, material);
    m.castShadow = !clear.has(material); m.receiveShadow = true;
    parent.add(m);
    return m;
  }
  // Box from x0..x1, y0..y1 up, z0..z1. Input mm, model in metres.
  function block(parent, x0, x1, y0, y1, z0, z1, material, shape = 'b') {
    const w = (x1 - x0) / 1000, h = (y1 - y0) / 1000, d = (z1 - z0) / 1000;
    const geo = shape === 'r' ? new RoundedBoxGeometry(w, h, d, 2, Math.min(w, h, d) * 0.3) : shape === 'c' ? new T.CylinderGeometry(0.5, 0.5, 1, 20) : shape === 'o' ? new T.SphereGeometry(0.5, 18, 12) : new T.BoxGeometry(w, h, d);
    if (shape === 'c' || shape === 'o') geo.scale(w, h, d);
    const m = mesh(geo, material, parent);
    m.position.set((x0 + x1) / 2000, (y0 + y1) / 2000, (z0 + z1) / 2000);
    return m;
  }
  function slab(loop, holes, depth, material, y, parent) {
    const pts = l => l.map(p => new T.Vector2(p.x / 1000, -p.y / 1000));
    const s = new T.Shape(pts(loop));
    s.holes = holes.map(h => new T.Path(pts(h)));
    const m = mesh(new T.ExtrudeGeometry(s, { depth, bevelEnabled: false }), material, parent);
    m.rotation.x = -Math.PI / 2; m.position.y = y;
    return m;
  }

  // paints: wall colour on the +normal and the -normal side, 0 = plain white
  function wallGroup(f, w, H, paints) {
    const g = new T.Group(), [p, q] = Plan.ends(f, w), L = Plan.wallLen(f, w), t = plan.thick, d = Plan.direction(f, w);
    const openings = f.openings.filter(o => o.wall === w.id);
    // Run square corners past the joint so the outside edge is closed.
    const past = id => f.walls.some(k => k !== w && (k.a === id || k.b === id) && Math.abs(Plan.direction(f, k).x * d.x + Plan.direction(f, k).y * d.y) < 0.01) ? t / 2 : 0;
    const e0 = past(w.a), e1 = past(w.b), top = H < plan.height ? mat.cut : mat.top;
    for (const b of Plan.wallBlocks(L, openings, H)) {
      const x0 = b.x0 === 0 ? -e0 : b.x0, x1 = b.x1 === L ? L + e1 : b.x1;
      block(g, x0, x1, b.y0, b.y1, -t / 2, t / 2, mat.wall);
      if (b.y1 >= H) block(g, x0, x1, H, H + 4, -t / 2, t / 2, top);
      paints.forEach((c, i) => { // a thin coat of paint, just short of the outside at the corners
        if (c) block(g, b.x0 === 0 && e0 ? 10 - e0 : x0, b.x1 === L && e1 ? L + e1 - 10 : x1, b.y0, b.y1, i ? -t / 2 - 5 : t / 2, i ? -t / 2 : t / 2 + 5, mat.walls[c]);
      });
    }
    for (const o of openings) {
      const x0 = o.pos - o.w / 2, x1 = o.pos + o.w / 2, y1 = Math.min(o.sill + o.h, H);
      if (y1 <= o.sill) continue;
      if (o.type === 'window') {
        block(g, x0, x1, o.sill, y1, -8, 8, mat.glass);
        const bar = 45, z = 30, full = y1 === o.sill + o.h;
        block(g, x0, x1, o.sill, Math.min(o.sill + bar, y1), -z, z, mat.frame);
        if (full) block(g, x0, x1, y1 - bar, y1, -z, z, mat.frame);
        for (const x of [x0, o.pos - bar / 2, x1 - bar]) block(g, x, x + bar, o.sill, y1, -z, z, mat.frame);
      } else {
        const leaf = new T.Group(), end = o.flip & 1, side = o.flip & 2 ? -1 : 1;
        leaf.position.set((end ? x1 : x0) / 1000, 0, side * t / 2000);
        leaf.rotation.y = end ? Math.PI + side * 1.35 : -side * 1.35;
        block(leaf, 0, o.w, 10, y1, -20, 20, mat.door);
        g.add(leaf);
      }
    }
    g.position.set(p.x / 1000, 0, p.y / 1000);
    g.rotation.y = -Math.atan2(q.y - p.y, q.x - p.x);
    return bake(g);
  }

  function goodsGroup(it) {
    const g = new T.Group();
    for (const [shape, role, ...b] of Items.parts(it, Plan.rise(plan))) block(g, ...b, role === 'main' ? mat.main[it.color] : mat.role[role], shape);
    bake(g);
    g.children.forEach(m => { m.userData.item = it.id; });
    return stand(g, it);
  }
  function stand(g, it) { g.position.set(it.x / 1000, 0.006, it.y / 1000); g.rotation.y = -it.rot * Math.PI / 180; return g; }

  function label(text, x, z) {
    const c = document.createElement('canvas'), k = c.getContext('2d'), font = '600 44px Barlow, sans-serif';
    k.font = font;
    c.width = Math.ceil(k.measureText(text).width) + 40; c.height = 68;
    k.font = font; k.fillStyle = '#ffffffe6'; k.beginPath(); k.roundRect(0, 0, c.width, 68, 14); k.fill();
    k.fillStyle = '#24282d'; k.textBaseline = 'middle'; k.fillText(text, 20, 36);
    const map = new T.CanvasTexture(c);
    map.colorSpace = T.SRGBColorSpace;
    const s = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, sizeAttenuation: false, toneMapped: false, fog: false }));
    s.userData.ratio = c.width / 68; s.renderOrder = 2;
    s.position.set(x, 0.25, z);
    return s;
  }

  const wells = i => i > 0 ? plan.floors[i - 1].items.filter(t => t.type === 'stairs') : [];
  const holesIn = (stairs, loop) => stairs.map(t => Plan.stairHole(t, loop)).filter(Boolean);
  const finishOf = info => info.finish || (real ? /mandi|dapur|wc|toilet|teras|garasi|cuci/i.test(info.name) ? 3 : 1 : 0);

  // Floors, walls and corner posts of floor i. put(full, low, facts) receives each upright piece.
  function shell(i, group, put) {
    const f = plan.floors[i], view = Plan.roomViews(f), { rooms } = view, low = Math.min(LOW, plan.height);
    for (const r of rooms) slab(r.poly, [...r.holes, ...holesIn(wells(i), r.poly)], 0.05, finishOf(r.info) ? mat.finish[finishOf(r.info)] : mat.floors[r.info.color], -0.045, group);
    for (const w of f.walls) {
      const d = Plan.direction(f, w), [p, q] = Plan.ends(f, w);
      const beside = (a, b) => rooms.find(r => r.loop.some((id, k) => id === a && r.loop[(k + 1) % r.loop.length] === b));
      const along = beside(w.a, w.b), against = beside(w.b, w.a), paints = [along?.info.paint || 0, against?.info.paint || 0];
      // out points away from the only room beside this wall; walls between two rooms, or beside none, have no outside.
      const out = !along === !against ? null : along ? { x: d.y, y: -d.x } : { x: -d.y, y: d.x };
      put(H => wallGroup(f, w, H, paints), low, { out, between: along && against, x: (p.x + q.x) / 2000, z: (p.y + q.y) / 2000 });
    }
    // Round posts close the corners that are not square.
    for (const id in f.nodes) {
      const ds = f.walls.filter(w => w.a === id || w.b === id).map(w => Plan.direction(f, w));
      if (!ds.some((a, k) => ds.slice(k + 1).some(b => { const c = Math.abs(a.x * b.x + a.y * b.y); return c > 0.01 && c < 0.999; }))) continue;
      put(H => {
        const g = new T.Group(), t = plan.thick / 2, n = f.nodes[id];
        block(g, -t, t, 0, H, -t, t, mat.wall, 'c'); block(g, -t, t, H, H + 4, -t, t, H < plan.height ? mat.cut : mat.top, 'c');
        g.position.set(n.x / 1000, 0, n.y / 1000);
        return g;
      }, low, { post: true });
    }
    return view;
  }
  // A whole floor that is only looked at: one mesh per material, kept until something in it changes.
  function stillFloor(i) {
    const last = i === plan.floors.length - 1, f = plan.floors[i];
    const key = JSON.stringify([f, wells(i), plan.height, plan.thick, last]), old = still.get(i);
    if (old?.key === key) return old.group;
    if (old) drop(old.group);
    const g = new T.Group(), { outlines } = shell(i, g, make => g.add(make(plan.height)));
    for (const it of f.items) g.add(goodsGroup(it));
    for (const o of outlines) {
      const loop = Plan.inset(o.poly, last ? -plan.thick / 2 - 400 : -plan.thick / 2);
      slab(loop, last ? [] : holesIn(f.items.filter(t => t.type === 'stairs'), loop), last ? 0.18 : 0.09, last ? mat.roof : mat.deck, plan.height / 1000 + 0.005, g);
    }
    still.set(i, { key, group: bake(g) });
    return g;
  }

  function build(nextPlan, nextCur) {
    const step = ready && nextCur !== cur;
    const from = cur; plan = nextPlan; cur = nextCur;
    if (model) { for (const s of still.values()) s.group.removeFromParent(); drop(model); }
    model = new T.Group(); walls = []; labels = []; goods = new Map(); ring = null;
    const pitch = Plan.rise(plan) / 1000, all = mode === 'roof', shown = all ? plan.floors.length : cur + 1;
    const pts = plan.floors.flatMap(f => Object.values(f.nodes)), xs = pts.length ? pts.map(p => p.x / 1000) : [0, 6], zs = pts.length ? pts.map(p => p.y / 1000) : [0, 6];
    const x0 = Math.min(...xs), x1 = Math.max(...xs), z0 = Math.min(...zs), z1 = Math.max(...zs), cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
    size = Math.hypot(x1 - x0, z1 - z0, shown * pitch);
    if (real) {
      const lawn = slab([[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => ({ x: (cx + i * 400) * 1000, y: (cz + j * 400) * 1000 })), [], 0.02, mat.grass, -0.1, model);
      lawn.castShadow = false;
      block(model, (x0 - 0.9) * 1000, (x1 + 0.9) * 1000, -150, -48, (z0 - 0.9) * 1000, (z1 + 0.9) * 1000, mat.finish[4]);
    } else block(model, (x0 - 1.2) * 1000, (x1 + 1.2) * 1000, -350, -50, (z0 - 1.2) * 1000, (z1 + 1.2) * 1000, mat.base);
    for (const i of still.keys()) if (i >= plan.floors.length) { drop(still.get(i).group); still.delete(i); }
    for (let i = 0; i < shown; i++) {
      if (i === cur && !all) continue;
      const g = stillFloor(i); g.position.y = i * pitch; model.add(g);
    }
    if (!all) {
      const here = new T.Group(); here.position.y = cur * pitch; model.add(here);
      const { rooms } = shell(cur, here, (make, low, facts) => { const w = { full: make(plan.height), low: make(low), ...facts }; walls.push(w); here.add(w.full, w.low); });
      for (const it of plan.floors[cur].items) { const g = goodsGroup(it); goods.set(it.id, g); here.add(g); }
      for (const r of rooms) { const s = label(r.info.name, r.info.x / 1000, r.info.y / 1000); labels.push(s); here.add(s); }
    }
    scene.add(model);
    model.userData = { cx, cz, base: all ? 0 : cur * pitch, high: all ? shown * pitch / 2 : 0.6 };
    const y = model.userData.base;
    sun.position.set(cx - size * 0.7, y + size * 1.3, cz + size * 0.45);
    sun.target.position.set(cx, y, cz);
    Object.assign(sun.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 0.1, far: size * 5 });
    sun.shadow.camera.updateProjectionMatrix();
    controls.minDistance = 2; controls.maxDistance = size * 6;
    if (!ready) { ready = true; fit(); }
    else if (step && !all) { const up = (cur - from) * pitch; controls.target.y += up; camera.position.y += up; }
    select(picked); redraw(true);
  }

  // ---------- touching the model ----------
  const ray = new T.Raycaster(), plane = new T.Plane(new T.Vector3(0, 1, 0)), spot = new T.Vector3();
  let hold = null;
  function aim(e) {
    const r = dom.getBoundingClientRect();
    ray.setFromCamera(new T.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), camera);
    plane.constant = -(model.userData.base);
    return ray.ray.intersectPlane(plane, spot) ? { x: spot.x * 1000, y: spot.z * 1000 } : null;
  }
  const itemHit = () => ray.intersectObjects([...goods.values()], true)[0]?.object.userData.item ?? null;
  // On the parent in the capture phase, so the camera controls are already off when they see the touch.
  box.addEventListener('pointerdown', e => {
    if (e.target !== dom || !model) return;
    if (hold) { if (hold.id !== e.pointerId && !hold.drag) hold.off = true; return; }
    const p = aim(e), item = itemHit();
    hold = { id: e.pointerId, x: e.clientX, y: e.clientY, item, p };
    if (item && p && item === picked && on.grab(item)) {
      const g = goods.get(item);
      hold.drag = true; hold.dx = g.position.x * 1000 - p.x; hold.dy = g.position.z * 1000 - p.y;
      controls.enabled = false; dom.setPointerCapture(e.pointerId);
    }
  }, true);
  box.addEventListener('pointermove', e => {
    if (hold?.id !== e.pointerId) return;
    if (!hold.moved && Math.hypot(e.clientX - hold.x, e.clientY - hold.y) < 8) return;
    hold.moved = true;
    const p = hold.drag && aim(e);
    if (p) { stand(goods.get(hold.item), on.drag(hold.item, p.x + hold.dx, p.y + hold.dy)); frameRing(); redraw(true); }
  }, true);
  function release(e) {
    if (hold?.id !== e.pointerId) return;
    const h = hold; hold = null; controls.enabled = true;
    if (h.drag) on.drop();
    else if (!h.moved && !h.off && e.type === 'pointerup' && mode !== 'roof') on.tap({ item: h.item, ...h.p });
  }
  box.addEventListener('pointerup', release, true);
  box.addEventListener('pointercancel', release, true);
  const controls = new OrbitControls(camera, dom);
  controls.enableDamping = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  controls.maxPolarAngle = Math.PI / 2 - 0.03;

  function frameRing() { const g = goods.get(picked); if (ring && g) { ring.position.x = g.position.x; ring.position.z = g.position.z; ring.rotation.y = g.rotation.y; } }
  function select(id) {
    picked = id;
    if (ring) { drop(ring); ring = null; }
    const g = goods.get(id), it = g && plan.floors[cur].items.find(t => t.id === id);
    if (it) {
      const h = Items.catalog[it.type].h / 1000 + 0.05, geo = new T.BoxGeometry(it.w / 1000 + 0.06, h, it.d / 1000 + 0.06);
      ring = new T.LineSegments(new T.EdgesGeometry(geo), mat.pick); geo.dispose();
      ring.position.y = h / 2; g.parent.add(ring); frameRing();
    }
    redraw();
  }

  // ---------- drawing and camera ----------
  function cutWalls() {
    let changed = false;
    for (const w of walls) {
      let low = mode === 'cut';
      if (mode === 'auto') low = !!(w.post || w.between || (w.out && (camera.position.x - w.x) * w.out.x + (camera.position.z - w.z) * w.out.y > 0));
      if (w.low.visible !== low || w.full.visible === low) { w.low.visible = low; w.full.visible = !low; changed = true; }
    }
    return changed;
  }
  let shadows = true;
  function draw() {
    frame = 0;
    if (!box.clientWidth || !model) return;
    const moving = controls.update();
    if (cutWalls() || shadows) { renderer.shadowMap.needsUpdate = true; shadows = false; }
    for (const s of labels) { s.visible = mode === 'auto' || mode === 'cut'; const h = 22 / box.clientHeight * 2 * Math.tan(camera.fov * Math.PI / 360); s.scale.set(h * s.userData.ratio, h, 1); }
    renderer.render(scene, camera);
    if (moving) redraw();
  }
  function redraw(withShadows) { shadows ||= !!withShadows; frame ||= requestAnimationFrame(draw); }
  controls.addEventListener('change', () => redraw());

  function look(yaw, pitch, far) {
    const t = controls.target, r = Math.cos(pitch) * far;
    camera.position.set(t.x + Math.sin(yaw) * r, t.y + Math.sin(pitch) * far, t.z + Math.cos(yaw) * r);
    redraw();
  }
  const pose = () => { const v = camera.position.clone().sub(controls.target), far = v.length(); return { yaw: Math.atan2(v.x, v.z), pitch: Math.asin(v.y / far), far }; };
  function fit(top) {
    const { cx, cz, base, high } = model.userData, half = HALF * Math.min(1, wideNow / tallest);
    controls.target.set(cx, base + high, cz);
    look(top ? 0 : 0.55, top ? 1.56 : mode === 'roof' ? 0.45 : 0.85, (size / 2 + 1.5) / half * 1.12);
  }
  function turn(angle, up = 0) { const p = pose(); look(p.yaw + angle, Plan.clamp(p.pitch + up, 0.05, 1.56), p.far); }
  function zoom(k) { const p = pose(); look(p.yaw, p.pitch, Plan.clamp(p.far * k, controls.minDistance, controls.maxDistance)); }

  // When a panel takes height away, the view is cropped instead of shrunk, and the picked item stays in sight.
  function resize() {
    const w = box.clientWidth, h = box.clientHeight;
    if (!w) return;
    tallest = w === wideNow ? Math.max(tallest, h) : h; wideNow = w;
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.fov = 2 * Math.atan(HALF * h / tallest) * 180 / Math.PI;
    camera.updateProjectionMatrix();
    const g = goods.get(picked);
    if (g) {
      camera.updateMatrixWorld();
      const at = g.getWorldPosition(new T.Vector3()), v = at.clone().project(camera);
      if (Math.abs(v.x) > 0.8 || Math.abs(v.y) > 0.7) { at.sub(controls.target).setY(0); controls.target.add(at); camera.position.add(at); }
    }
    redraw();
  }
  new ResizeObserver(resize).observe(box);
  resize(); setLook(false);

  return {
    build, fit, turn, zoom, select, setLook,
    setMode(m) { const swap = (m === 'roof') !== (mode === 'roof'); mode = m; if (swap && plan) { build(plan, cur); fit(); } redraw(true); },
    centre: () => ({ x: controls.target.x * 1000, y: controls.target.z * 1000 }),
    // for tests: where a plan point shows on screen, and what one frame costs
    screen(x, y) { const v = new T.Vector3(x / 1000, model.userData.base + 0.1, y / 1000).project(camera), r = dom.getBoundingClientRect(); return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height]; },
    info: () => ({ calls: renderer.info.render.calls, triangles: renderer.info.render.triangles, geometries: renderer.info.memory.geometries }),
  };
}
