// The 3D model. Three.js is only downloaded the first time this view is opened.
async function createView3D(box) {
  const [T, { OrbitControls }] = await Promise.all([import('three'), import('three/addons/controls/OrbitControls.js')]);
  const renderer = new T.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFSoftShadowMap;
  renderer.shadowMap.autoUpdate = false;
  renderer.domElement.setAttribute('role', 'img');
  renderer.domElement.setAttribute('aria-label', 'Model 3D rumah');
  // See app.js: stops a quick turn from swallowing the next tap on a button.
  renderer.domElement.addEventListener('touchstart', e => e.preventDefault(), { passive: false });
  box.prepend(renderer.domElement);

  const scene = new T.Scene();
  scene.background = new T.Color('#f7dd77');
  scene.add(new T.HemisphereLight('#ffffff', '#dcdce2', 1.75));
  const sun = new T.DirectionalLight('#fffaf0', 1.7);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  sun.shadow.normalBias = 0.004;
  sun.shadow.bias = -0.0008;
  scene.add(sun, sun.target);
  const camera = new T.PerspectiveCamera(38, 1, 0.1, 2000);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  controls.maxPolarAngle = Math.PI / 2 - 0.03;

  const paint = (color, o = {}) => new T.MeshStandardMaterial({ color, roughness: 0.95, ...o });
  const mat = {
    wall: paint('#ffffff'), cut: paint('#4b5057'), top: paint('#efece4'), base: paint('#e2c08d'), roof: paint('#d9583f'), door: paint('#b9773f'),
    glass: paint('#8fc4dd', { transparent: true, opacity: 0.45, roughness: 0.1 }), frame: paint('#4b5057'),
    floors: Plan.COLORS.map(c => paint(c)),
  };
  const LOW = 1000;
  let model = null, walls = [], labels = [], roof = null, mode = 'auto', frame = 0, size = 10;

  function drop(obj) {
    obj.traverse(o => { if (o.isMesh) o.geometry.dispose(); if (o.isSprite) { o.material.map.dispose(); o.material.dispose(); } });
    scene.remove(obj);
  }
  function mesh(geo, material, parent) {
    const m = new T.Mesh(geo, material);
    m.castShadow = material !== mat.glass; m.receiveShadow = true;
    parent.add(m);
    return m;
  }
  // Box from x0..x1 along the wall, y0..y1 up, z0..z1 across. Input mm, model in metres.
  function block(parent, x0, x1, y0, y1, z0, z1, material) {
    const m = mesh(new T.BoxGeometry((x1 - x0) / 1000, (y1 - y0) / 1000, (z1 - z0) / 1000), material, parent);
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

  function wallGroup(plan, f, w, H) {
    const g = new T.Group(), [p, q] = Plan.ends(f, w), L = Plan.wallLen(f, w), t = plan.thick, d = Plan.direction(f, w);
    const openings = f.openings.filter(o => o.wall === w.id);
    // Run square corners past the joint so the outside edge is closed.
    const past = id => f.walls.some(k => k !== w && (k.a === id || k.b === id) && Math.abs(Plan.direction(f, k).x * d.x + Plan.direction(f, k).y * d.y) < 0.01) ? t / 2 : 0;
    const e0 = past(w.a), e1 = past(w.b), top = H < plan.height ? mat.cut : mat.top;
    for (const b of Plan.wallBlocks(L, openings, H)) {
      const cap = b.y1 >= H ? top : mat.wall;
      block(g, b.x0 === 0 ? -e0 : b.x0, b.x1 === L ? L + e1 : b.x1, b.y0, b.y1, -t / 2, t / 2, [mat.wall, mat.wall, cap, mat.wall, mat.wall, mat.wall]);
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
    return g;
  }

  function label(text, x, z) {
    const c = document.createElement('canvas'), k = c.getContext('2d'), font = '600 44px Barlow, sans-serif';
    k.font = font;
    c.width = Math.ceil(k.measureText(text).width) + 40; c.height = 68;
    k.font = font; k.fillStyle = '#ffffffe6'; k.beginPath(); k.roundRect(0, 0, c.width, 68, 14); k.fill();
    k.fillStyle = '#24282d'; k.textBaseline = 'middle'; k.fillText(text, 20, 36);
    const map = new T.CanvasTexture(c);
    map.colorSpace = T.SRGBColorSpace;
    const s = new T.Sprite(new T.SpriteMaterial({ map, depthTest: false, sizeAttenuation: false }));
    s.userData.ratio = c.width / 68;
    s.position.set(x, 0.25, z);
    return s;
  }

  function build(plan) {
    const first = !model;
    if (model) drop(model);
    model = new T.Group(); walls = []; labels = []; roof = new T.Group();
    const f = plan.floors[0], { rooms, outlines } = Plan.roomViews(f), pts = Object.values(f.nodes);
    const xs = pts.length ? pts.map(p => p.x / 1000) : [0, 6], zs = pts.length ? pts.map(p => p.y / 1000) : [0, 6];
    const x0 = Math.min(...xs), x1 = Math.max(...xs), z0 = Math.min(...zs), z1 = Math.max(...zs), cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
    size = Math.hypot(x1 - x0, z1 - z0, 3);
    const plate = mesh(new T.BoxGeometry(x1 - x0 + 2.4, 0.3, z1 - z0 + 2.4), mat.base, model);
    plate.position.set(cx, -0.2, cz);
    for (const r of rooms) {
      slab(r.poly, r.holes, 0.05, mat.floors[r.info.color], -0.045, model);
      const s = label(r.info.name, r.info.x / 1000, r.info.y / 1000);
      labels.push(s); model.add(s);
    }
    for (const w of f.walls) {
      const [p, q] = Plan.ends(f, w), d = Plan.direction(f, w);
      const along = rooms.filter(r => r.loop.some((id, i) => id === w.a && r.loop[(i + 1) % r.loop.length] === w.b)).length;
      const against = rooms.filter(r => r.loop.some((id, i) => id === w.b && r.loop[(i + 1) % r.loop.length] === w.a)).length;
      const full = wallGroup(plan, f, w, plan.height), low = wallGroup(plan, f, w, Math.min(LOW, plan.height));
      // out points away from the only room beside this wall; walls between two rooms, or beside none, have no outside.
      const out = along === against ? null : along ? { x: d.y, y: -d.x } : { x: -d.y, y: d.x };
      walls.push({ full, low, out, between: along && against, x: (p.x + q.x) / 2000, z: (p.y + q.y) / 2000 });
      model.add(full, low);
    }
    // Round posts close the corners that are not square.
    for (const id in f.nodes) {
      const ds = f.walls.filter(w => w.a === id || w.b === id).map(w => Plan.direction(f, w));
      if (!ds.some((a, i) => ds.slice(i + 1).some(b => { const c = Math.abs(a.x * b.x + a.y * b.y); return c > 0.01 && c < 0.999; }))) continue;
      const post = H => { const m = mesh(new T.CylinderGeometry(plan.thick / 2000, plan.thick / 2000, H / 1000, 16), [mat.wall, H < plan.height ? mat.cut : mat.top, mat.wall], model); m.position.set(f.nodes[id].x / 1000, H / 2000, f.nodes[id].y / 1000); return m; };
      walls.push({ full: post(plan.height), low: post(Math.min(LOW, plan.height)), post: true });
    }
    for (const o of outlines) slab(Plan.inset(o.poly, -plan.thick / 2 - 400), [], 0.18, mat.roof, plan.height / 1000 + 0.005, roof);
    model.add(roof);
    scene.add(model);
    sun.position.set(cx - size * 0.7, size * 1.3, cz + size * 0.45);
    sun.target.position.set(cx, 0, cz);
    Object.assign(sun.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 0.1, far: size * 4 });
    sun.shadow.camera.updateProjectionMatrix();
    controls.minDistance = 2; controls.maxDistance = size * 6;
    model.userData = { cx, cz };
    if (first) fit(); else redraw(true);
  }

  function cutWalls() {
    let changed = false;
    for (const w of walls) {
      let low = mode === 'cut';
      if (mode === 'auto') low = w.post || w.between || (!!w.out && (camera.position.x - w.x) * w.out.x + (camera.position.z - w.z) * w.out.y > 0);
      low = !!low;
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
    roof.visible = mode === 'roof';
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
    const { cx, cz } = model.userData, half = Math.tan(camera.fov * Math.PI / 360) * Math.min(1, camera.aspect);
    controls.target.set(cx, 0.6, cz);
    look(top ? 0 : 0.55, top ? 1.56 : 0.85, (size / 2 + 1.5) / half * 1.12);
  }
  function turn(angle, up = 0) { const p = pose(); look(p.yaw + angle, Plan.clamp(p.pitch + up, 0.05, 1.56), p.far); }
  function zoom(k) { const p = pose(); look(p.yaw, p.pitch, Plan.clamp(p.far * k, controls.minDistance, controls.maxDistance)); }

  new ResizeObserver(() => {
    if (!box.clientWidth) return;
    renderer.setSize(box.clientWidth, box.clientHeight);
    camera.aspect = box.clientWidth / box.clientHeight;
    camera.updateProjectionMatrix();
    redraw();
  }).observe(box);
  renderer.setSize(box.clientWidth, box.clientHeight);
  camera.aspect = box.clientWidth / box.clientHeight;
  camera.updateProjectionMatrix();

  return { build, fit, turn, zoom, setMode(m) { mode = m; redraw(true); }, info: () => renderer.info.render };
}
