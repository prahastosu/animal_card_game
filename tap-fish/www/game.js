"use strict";
const $ = id => document.getElementById(id);
const LIMITS = [5, 10, 20, 30, 40], NEW_BOOST = 15, PLANTS = 24;
const rnd = (a, b) => a + Math.random() * (b - a);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// ---- places ----
// water = colours from top to bottom; start = decorations already there on the first visit: [id, across, how far to the front]
const PLACES = {
  reef: { name: "Coral reef", icon: "ocellaris-clownfish", water: ["#7fe0ee", "#2fb1d8", "#1a78b4"], hills: ["#2a94c4", "#2384b3"], floor: "#f3d99a", speck: "#e4c27c", light: .08,
    start: [["sea-fan", .13, 0], ["table-coral", .82, .05], ["staghorn-coral", .3, .1], ["magnificent-anemone", .62, .3], ["blue-sea-star", .4, .85], ["giant-clam", .86, .8]] },
  farm: { name: "Seaweed farm", icon: "green-turtle", water: ["#a4f0e4", "#4fcfc8", "#2a9fae"], hills: ["#3fb8b8", "#36aab0"], floor: "#f6e6b8", speck: "#dcc88e", light: .12,
    start: [["seaweed-line", .24, 0], ["seaweed-line", .72, .15], ["green-eucheuma", .48, .5], ["red-eucheuma", .15, .75], ["sea-grapes", .85, .8]] },
  kelp: { name: "Kelp forest", icon: "sea-otter", water: ["#a8dcb8", "#3f9f94", "#1f6570"], hills: ["#2f857f", "#27737a"], floor: "#c9b98c", speck: "#a8976a", light: .1,
    start: [["giant-kelp", .1, 0], ["giant-kelp", .9, .1], ["bull-kelp", .7, 0], ["purple-sea-urchin", .3, .6], ["plumose-anemone", .55, .4], ["sunflower-star", .8, .85]] },
  deep: { name: "Deep ocean", icon: "anglerfish", water: ["#123a63", "#0b2142", "#060f24"], hills: ["#0d2747", "#0a1f3a"], floor: "#3a4358", speck: "#2c3447", light: 0,
    start: [["black-smoker", .78, 0], ["giant-tube-worms", .55, .2], ["bamboo-coral", .15, .1], ["sea-lily", .35, .5], ["sea-pig", .2, .85]] },
  ice: { name: "Icy sea", icon: "emperor-penguin", water: ["#dff4fa", "#7cc4de", "#2f7fa8"], hills: ["#5fa9c8", "#4a94b8"], floor: "#b9c4c8", speck: "#98a6ac", light: .14,
    start: [["volcano-sponge", .18, .1], ["antarctic-soft-coral", .78, .2], ["dahlia-anemone", .5, .6], ["common-brittle-star", .3, .85]] },
  ocean: { name: "Open ocean", icon: "blue-marlin", water: ["#5cc3f0", "#1f7fd0", "#0f3f8c"], hills: ["#1a5fae", "#17549c"], floor: "#7f93a8", speck: "#6a7e94", light: .08,
    start: [["black-coral", .15, .1], ["sea-whip", .8, .2], ["rock", .6, .5]] },
  mangrove: { name: "Mangrove", icon: "mudskipper", water: ["#d4e8a8", "#8fbf94", "#4f8a78"], hills: ["#74a884", "#669a7c"], floor: "#a88a62", speck: "#8d7150", light: .1,
    start: [["mangrove-roots", .14, 0], ["mangrove-roots", .8, .1], ["turtle-grass", .5, .3], ["mangrove-seedling", .33, .55], ["pacific-oyster", .72, .8]] },
  stream: { name: "Highland stream", icon: "rainbow-trout", water: ["#e4fbff", "#8fdcea", "#4aa9c4"], hills: ["#7fb8b4", "#6aa3a4"], floor: "#b9b4a4", speck: "#918c7e", light: .16,
    start: [["river-stones", .16, 0], ["mossy-rock", .84, .1], ["water-crowfoot", .62, .05], ["willow-moss", .36, .5], ["river-stones", .72, .85]] },
  forest: { name: "Rainforest river", icon: "asian-arowana", water: ["#cfe08a", "#8a9f4a", "#4f5f34"], hills: ["#5f7238", "#526430"], floor: "#8a6a44", speck: "#6b5032", light: .08,
    start: [["driftwood", .2, 0], ["giant-water-lily", .82, 0], ["amazon-sword", .55, .3], ["java-fern", .38, .75], ["golden-apple-snail", .74, .85]] },
  pond: { name: "Fish pond", icon: "koi", water: ["#c8f0c0", "#74c4a0", "#3f8f80"], hills: ["#5aa58c", "#4c957e"], floor: "#c4b48c", speck: "#a3946e", light: .12,
    start: [["water-lily", .15, 0], ["sacred-lotus", .83, .05], ["tape-grass", .6, .1], ["hornwort", .34, .3], ["golden-apple-snail", .5, .85]] },
};

// ---- saved progress ----
function readSave(text) {
  let s;
  try { s = JSON.parse(text); } catch { s = null; }
  const found = new Set(Array.isArray(s?.found) ? s.found.filter(id => ANIMALS.some(a => a.id === id)) : []);
  return {
    found,
    // the animals she chose for each place; none = any animal may come
    only: Object.fromEntries(Object.keys(PLACES).map(p => [p, ANIMALS.filter(a => found.has(a.id) && a.places.includes(p) && Array.isArray(s?.only?.[p]) && s.only[p].includes(a.id)).map(a => a.id)])),
    limit: LIMITS.includes(s?.limit) ? s.limit : 20,
    sound: s?.sound !== false,
    lang: ["en", "id"].includes(s?.lang) ? s.lang : /^(id|in)\b/.test(navigator.language) ? "id" : "en",
    place: Object.keys(PLACES).includes(s?.place) ? s.place : "reef",
    decor: Object.fromEntries(Object.entries(PLACES).map(([id, p]) => [id, (Array.isArray(s?.decor?.[id]) ? s.decor[id] : p.start)
      .filter(d => Array.isArray(d) && DECOR.some(a => a.id === d[0] && a.places.includes(id)) && d[1] >= 0 && d[1] <= 1 && d[2] >= 0 && d[2] <= 1).slice(-PLANTS)])),
  };
}
let stored = null;
try { stored = localStorage.getItem("tapfish"); } catch { /* storage blocked: play without saving */ }
const save = readSave(stored);
function store() {
  try { localStorage.setItem("tapfish", JSON.stringify({ found: [...save.found], only: save.only, limit: save.limit, sound: save.sound, lang: save.lang, place: save.place, decor: save.decor })); } catch { /* same */ }
}

// ---- which animal comes next ----
/** Index of a random entry; bigger weights come up more often. */
function lot(weights) {
  let r = Math.random() * weights.reduce((sum, w) => sum + w, 0);
  return Math.max(0, weights.findIndex(w => (r -= w) < 0));
}
function pick(found, place = save.place) {
  const here = ANIMALS.filter(a => save.only[place].length ? save.only[place].includes(a.id) : a.places.includes(place));
  return here[lot(here.map(a => found.has(a.id) ? 1 : NEW_BOOST))];
}

// ---- sound ----
let ac;
function tone(from, to, at, len, vol, type = "sine") {
  if (!save.sound || !ac) return;
  const t = ac.currentTime + at, o = ac.createOscillator(), g = ac.createGain();
  o.type = type;
  o.frequency.setValueAtTime(from, t);
  o.frequency.exponentialRampToValueAtTime(to, t + len);
  g.gain.setValueAtTime(vol, t);
  g.gain.exponentialRampToValueAtTime(.001, t + len);
  o.connect(g).connect(ac.destination);
  o.start(t);
  o.stop(t + len);
}
const pop = () => { const f = rnd(.85, 1.2); tone(320 * f, 760 * f, 0, .11, .22); };
const swish = () => tone(620, 240, 0, .16, .15);
const chime = notes => notes.forEach((f, i) => tone(f, f, i * .1, .45, .13, "triangle"));
addEventListener("pointerdown", () => {
  ac ||= new (window.AudioContext || window.webkitAudioContext)();
  if (ac.state === "suspended") ac.resume();
}, true);

const fish = [], plants = [], bits = [], pictures = {};

// ---- sea ----
const sea = $("sea"), ctx = sea.getContext("2d"), back = document.createElement("canvas");
let W, H, DPR, time = 0;
const sandAt = (x, w, h) => h * .81 + Math.sin(x / w * 5 + 1) * h * .015, sandY = x => sandAt(x, W, H);
/** What makes each place look like itself, drawn behind the hills. */
const SCENERY = {
  reef(b, w, h) {
    b.fillStyle = "#ffffff1c";
    for (const [x, r] of [[.1, .13], [.3, .08], [.72, .1], [.92, .15]]) { b.beginPath(); b.ellipse(w * x, h * .8, r * w, r * h * .8, 0, Math.PI, 0); b.fill(); }
  },
  farm(b, w, h) {
    b.lineCap = "round";
    for (const [y, k, a] of [[.42, .5, "44"], [.55, .75, "77"]]) {
      b.strokeStyle = "#7a6238" + a; b.lineWidth = w * .008 * k + 1;
      for (let x = .06; x < 1; x += .22 * k) { b.beginPath(); b.moveTo(w * x, h * y); b.lineTo(w * x, h * .85); b.stroke(); }
      b.beginPath(); b.moveTo(0, h * (y + .02)); b.lineTo(w, h * (y + .02)); b.stroke();
      b.fillStyle = "#5f8a3c" + a;
      for (let x = .02; x < 1; x += .055 * k) { b.beginPath(); b.ellipse(w * x, h * (y + .04), w * .014 * k + 1, h * .024 * k, 0, 0, 7); b.fill(); }
    }
  },
  kelp(b, w, h) {
    b.lineCap = "round";
    for (let i = 0; i < 11; i++) {
      const x = w * (.03 + i * .095), a = i % 2 ? "3a" : "26";
      b.strokeStyle = b.fillStyle = "#1f4a34" + a; b.lineWidth = w * .008 + 1;
      b.beginPath(); b.moveTo(x, h * .85); b.quadraticCurveTo(x + w * .05, h * .4, x, 0); b.stroke();
      for (let y = .06; y < .8; y += .07) { b.beginPath(); b.ellipse(x + w * (.025 + .02 * (i * 3 % 2)) * (Math.round(y * 14) % 2 ? 1 : -1) + w * .05 * 2 * y * (1 - y), h * y, w * .035, h * .009, .5, 0, 7); b.fill(); }
    }
  },
  deep(b, w, h) {
    const glow = b.createRadialGradient(w * .78, h * .8, 0, w * .78, h * .8, w * .5);
    glow.addColorStop(0, "#ff8a4c33"); glow.addColorStop(1, "#ff8a4c00");
    b.fillStyle = glow; b.fillRect(0, 0, w, h);
  },
  ice(b, w, h) {
    for (const [c, y, k] of [["#a9dcec", .13, 9], ["#ffffff", .085, 7]]) {
      b.fillStyle = c; b.beginPath(); b.moveTo(0, 0);
      for (let i = 0; i <= k; i++) b.lineTo(w * i / k, h * (y - (i % 2) * .05 + (i * 7 % 3) * .012));
      b.lineTo(w, 0); b.fill();
    }
  },
  ocean(b, w, h) {
    b.fillStyle = "#ffffff16";
    for (let i = 0; i < 46; i++) { const a = i * 2.4, d = Math.sqrt(i / 46); b.beginPath(); b.ellipse(w * (.68 + Math.cos(a) * d * .22), h * (.34 + Math.sin(a) * d * .07), w * .014, w * .005, 0, 0, 7); b.fill(); }
  },
  mangrove(b, w, h) {
    b.lineCap = "round"; b.strokeStyle = "#4a3a2430";
    for (const [x, k] of [[.12, 1], [.42, .7], [.68, .8], [.93, 1]]) {
      b.lineWidth = w * .05 * k; b.beginPath(); b.moveTo(w * x, 0); b.lineTo(w * x, h * .4); b.stroke();
      b.lineWidth = w * .016 * k + 1;
      for (const d of [-3, -2, -1, 1, 2, 3]) { b.beginPath(); b.moveTo(w * x, h * (.16 + Math.abs(d) * .05)); b.quadraticCurveTo(w * (x + d * .045 * k), h * .36, w * (x + d * .05 * k), h * .85); b.stroke(); }
    }
  },
  stream(b, w, h) {  // a waterfall on the right and the ripples of fast water
    b.fillStyle = "#ffffff38";
    b.beginPath(); b.moveTo(w * .74, 0); b.quadraticCurveTo(w * .7, h * .4, w * .64, h * .85); b.lineTo(w, h * .85); b.lineTo(w * .96, 0); b.fill();
    b.lineCap = "round"; b.strokeStyle = "#ffffff50";
    for (let i = 0; i < 7; i++) { b.lineWidth = w * .006 + 1; b.beginPath(); b.moveTo(w * (.77 + i * .028), 0); b.quadraticCurveTo(w * (.75 + i * .034), h * .4, w * (.69 + i * .046), h * (.6 + i * 3 % 4 * .05)); b.stroke(); }
    for (let i = 0; i < 14; i++) { const x = w * (i * 37 % 64) / 100, y = h * (.12 + i * 23 % 56 / 100); b.lineWidth = 2; b.beginPath(); b.moveTo(x, y); b.quadraticCurveTo(x + w * .04, y - h * .012, x + w * .08, y); b.stroke(); }
  },
  forest(b, w, h) {  // flooded trees, hanging roots and leaves
    b.lineCap = "round"; b.strokeStyle = "#33401f40";
    for (const [x, k] of [[.08, 1], [.3, .6], [.56, .8], [.9, 1.1]]) {
      b.lineWidth = w * .07 * k; b.beginPath(); b.moveTo(w * x, 0); b.lineTo(w * x, h * .85); b.stroke();
      b.lineWidth = w * .03 * k; for (const d of [-1, 1]) { b.beginPath(); b.moveTo(w * x, h * .56); b.quadraticCurveTo(w * (x + d * .03), h * .74, w * (x + d * .08 * k), h * .85); b.stroke(); }
    }
    b.strokeStyle = "#33401f55"; b.fillStyle = "#4f7a2c66";
    for (let i = 0; i < 9; i++) {
      const x = w * (.03 + i * .118), y = h * (.12 + i * 5 % 4 * .06);
      b.lineWidth = 2 + w * .002; b.beginPath(); b.moveTo(x, 0); b.quadraticCurveTo(x + w * .015, y / 2, x, y); b.stroke();
      for (let j = 1; j < 4; j++) { b.beginPath(); b.ellipse(x + (j % 2 ? 1 : -1) * w * .016, y * j / 3, w * .02, h * .008, j % 2 ? .5 : -.5, 0, 7); b.fill(); }
    }
  },
  pond(b, w, h) {  // stone wall, lily pads seen from below
    b.fillStyle = "#2f6f6030";
    for (let r = 0; r < 5; r++) for (let i = -1; i < 7; i++) { b.beginPath(); b.roundRect(w * (i * .165 + r % 2 * .08), h * (.46 + r * .075), w * .155, h * .066, h * .014); b.fill(); }
    for (const [x, r] of [[.06, .07], [.22, .05], [.47, .06], [.63, .04], [.78, .075], [.95, .05]]) { b.fillStyle = "#3f8f4c88"; b.beginPath(); b.ellipse(w * x, h * .012, w * r, h * .016, 0, 0, 7); b.fill(); b.strokeStyle = "#3f7f4a55"; b.lineWidth = 2; b.beginPath(); b.moveTo(w * x, h * .02); b.quadraticCurveTo(w * (x + .02), h * .3, w * (x - .01), h * .8); b.stroke(); }
  },
};
function paint(b, id, w, h) {
  const p = PLACES[id], water = b.createLinearGradient(0, 0, 0, h);
  p.water.forEach((c, i) => water.addColorStop([0, .45, 1][i], c));
  b.fillStyle = water; b.fillRect(0, 0, w, h);
  SCENERY[id](b, w, h);
  const ground = (colour, y) => {
    b.fillStyle = colour; b.beginPath(); b.moveTo(0, h);
    for (let i = 0; i <= 40; i++) b.lineTo(w * i / 40, y(w * i / 40));
    b.lineTo(w, h); b.fill();
  };
  ground(p.hills[0], x => h * .71 + Math.sin(x / w * 7) * h * .045);
  ground(p.hills[1], x => h * .77 + Math.sin(x / w * 5 + 2) * h * .045);
  ground(p.floor, x => sandAt(x, w, h));
  b.fillStyle = p.speck;
  for (let i = 0; i < w / 14; i++) { b.beginPath(); b.ellipse(i * 97 % w, h * (.86 + i * 53 % 100 / 100 * .13), h * .008, h * .003, 0, 0, 7); b.fill(); }
}
function resize() {
  const oldW = W, oldH = H;
  W = innerWidth; H = innerHeight; DPR = Math.min(devicePixelRatio || 1, 2);
  sea.width = back.width = W * DPR; sea.height = back.height = H * DPR;
  const b = back.getContext("2d");
  b.scale(DPR, DPR);
  paint(b, save.place, W, H);
  for (const f of oldW ? fish : []) { f.x *= W / oldW; f.y *= H / oldH; dress(f); }
  plants.forEach(settle);
}

// ---- animals ----
const SPEED = { fish: [38, 75], eel: [28, 50], whale: [28, 50], ray: [28, 48], turtle: [20, 38], fly: [50, 85], squid: [25, 45], octopus: [16, 30], jelly: [6, 14], hover: [7, 15], float: [6, 14], walk: [8, 20], glide: [10, 18] };
const onFloor = f => f.a.move === "walk" || f.a.move === "glide";
const file = (a, form = 0) => `art/${a.id}-${form}.webp`;
function picture(a, form) {
  const src = file(a, form);
  return pictures[src] ||= new Promise((ok, no) => {
    const im = new Image();
    im.onload = () => ok(im);
    im.onerror = () => { delete pictures[src]; no(new Error(`missing picture ${src}`)); };
    im.src = src;
  });
}
/** Every animal of a species is the same size. True scale cannot fit (a blue whale is 800 sea slugs long),
 *  so lengths are squeezed: longer animals are always drawn longer, but 10 times the length shows as twice as long. */
function dress(f) {
  const k = clamp(Math.min(W, H) * .245, 78, 190) * f.a.length ** .3 / Math.max(f.a.w, f.a.h);
  f.w = f.a.w * k; f.h = f.a.h * k;
  f.skin = document.createElement("canvas");
  f.skin.width = Math.ceil(f.w * DPR); f.skin.height = Math.ceil(f.h * DPR);
  const c = f.skin.getContext("2d");
  c.drawImage(f.im, 0, 0, f.skin.width, f.skin.height);
}
function make(a, im, x, y) {
  const f = {
    a, im, x, y, row: rnd(0, .035), age: 0, phase: rnd(0, 7), dart: 0, puff: 0, glow: 0, leap: 0,
    dir: Math.random() < .5 ? -1 : 1, vy: 0, goalY: y, leaving: false,
    speed: rnd(...SPEED[a.move]), beat: clamp(a.length ** -.18, .55, 1.8),  // small animals beat their fins faster
  };
  f.face = f.dir;
  dress(f);
  return f;
}
function trim() {
  const here = fish.filter(f => !f.leaving);
  for (const f of here.slice(0, Math.max(0, here.length - save.limit))) f.leaving = true;
  while (fish.length > save.limit + 8) fish.splice(fish.findIndex(f => f.leaving), 1);
}
async function add(x, y) {
  pop();
  splash(x, y, 9);
  const place = save.place, a = pick(save.found), fresh = !save.found.has(a.id);
  if (fresh) { save.found.add(a.id); store(); }
  let im;
  try { im = await picture(a, lot(a.forms)); } catch (e) { console.error(e); return; }
  if (place !== save.place) return;  // she moved on while the picture loaded
  fish.push(make(a, im, x, y));
  trim();
  if (fresh) {
    chime([523, 659, 784]);
    flyToBook(a, x, y);
  }
}
function react(f) {
  swish();
  f.dart = 1;
  splash(f.x, f.y, 5);
  const can = tap => f.a.taps.includes(tap);
  if (can("puff")) f.puff = 2.2;
  if (can("ink")) for (let i = 0; i < 12; i++) bits.push({ kind: "ink", x: f.x, y: f.y, vx: rnd(-45, 45), vy: rnd(-35, 45), r: rnd(14, 30), life: 1.8 });
  if (can("leap") && save.place !== "deep" && !f.leap) { f.leap = 1.7; f.from = f.y; }
  if (can("blow")) for (let i = 0; i < 16; i++) bits.push({ kind: "bubble", x: f.x + f.dir * f.w * .3, y: f.y - f.h * .4, vx: rnd(-25, 25), vy: rnd(-260, -90), r: rnd(4, 11), life: rnd(1, 2) });
  if (f.a.glow) f.glow = 2.5;
  if (!onFloor(f)) f.goalY = rnd(.15, .7) * H;
}
function splash(x, y, n) {
  for (let i = 0; i < n; i++) bits.push({ kind: "bubble", x, y, vx: rnd(-50, 50), vy: rnd(-120, -30), r: rnd(3, 9), life: rnd(.8, 1.8) });
  if (bits.length > 220) bits.splice(0, bits.length - 220);
}

function move(f, dt) {
  f.age += dt; f.dart = Math.max(0, f.dart - dt); f.puff = Math.max(0, f.puff - dt); f.glow = Math.max(0, f.glow - dt);
  f.phase += dt * f.beat * (1 + f.dart * 2);
  const half = f.w / 2, how = f.a.move, floor = onFloor(f), backward = f.dart > 0 && f.a.taps.includes("back");
  if (f.leaving) f.x += f.dir * Math.max(220, W / 3) * dt;
  else {
    const jet = how === "octopus" || how === "squid" ? 1 + .8 * Math.sin(f.phase * 2.6) : 1;
    f.x += f.dir * f.speed * jet * (1 + f.dart * (backward ? -7 : floor ? 6 : 5)) * dt;
    if (backward) f.x = clamp(f.x, Math.min(half * .7, W / 2), Math.max(W - half * .7, W / 2));
    else if (f.x < half * .7) f.dir = 1;
    else if (f.x > W - half * .7) f.dir = -1;
    if (W < half * 1.4) f.x = W / 2;
  }
  f.face += clamp(f.dir - f.face, -dt * 5, dt * 5);
  if (f.leap) {  // up through the surface and back down
    f.leap = Math.max(0, f.leap - dt);
    const y = f.from - Math.sin((1 - f.leap / 1.7) * Math.PI) * (f.from + f.h * .7);
    if (y < 8 !== f.y < 8) splash(f.x, 10, 12);
    f.vy = clamp((y - f.y) / Math.max(dt, .001), -60, 60); f.y = y; f.goalY = f.from;
  } else if (floor) {
    const ground = sandY(f.x) + H * .085 - f.h / 2 + f.row * H;
    f.y = f.y < ground - 3 ? Math.min(ground, f.y + (120 + H * .2) * dt) : ground - Math.sin(Math.min(1, f.dart) * Math.PI) * 45;
  } else {
    if (how === "float") f.goalY = Math.max(f.h / 2 + 20, H * .16);
    else if (!f.leaving && Math.random() < dt / 5) f.goalY = f.y + rnd(-.2, .2) * H;
    f.goalY = clamp(f.goalY, Math.min(f.h / 2 + 10, H * .4), Math.max(H * .78 - f.h / 2, H * .4));
    f.vy += (clamp((f.goalY - f.y) * .8, -60, 60) * (1 + f.dart) - f.vy) * Math.min(1, dt * 2);
    f.y += f.vy * dt;
  }
}

// ---- movement: each still picture is cut into thin strips that shift and squeeze ----
/** Upright strips from head (u = 1, right) to tail (u = 0); bend(u) gives [shift down, width factor, height factor]. */
function cols(c, s, w, h, n, bend) {
  const sw = s.width / n;
  let x = w / 2;
  for (let i = n; i--;) {
    const [dy, kx, ky] = bend((i + .5) / n), dw = w / n * kx;
    x -= dw;
    c.drawImage(s, i * sw, 0, Math.min(sw + 1, s.width - i * sw), s.height, x, dy - h * ky / 2, dw + 1 / DPR, h * ky);
  }
}
/** Flat strips from top (v = 0) to bottom (v = 1); bend(v) gives [shift right, width factor, height factor]. The strip at `hold` keeps its place. */
function rows(c, s, w, h, n, hold, bend) {
  const sh = s.height / n, strips = [];
  let y = 0, held = 0;
  for (let i = 0; i < n; i++) {
    const b = bend((i + .5) / n), dh = h / n * b[2];
    strips.push([b, y, dh]);
    y += dh;
    if ((i + 1) / n <= hold + 1e-6) held = y;
  }
  const top = h * (hold - .5) - held;
  strips.forEach(([[dx, kx], y0, dh], i) => c.drawImage(s, 0, i * sh, s.width, Math.min(sh + 1, s.height - i * sh), dx - w * kx / 2, top + y0, w * kx, dh + 1 / DPR));
}
/** Draws the lower part in strips that lift one after another: walking legs, or flippers when all lift together. */
function legs(c, s, w, h, n, lift) {
  const hip = .55, sy = s.height * hip, sw = s.width / n;
  c.drawImage(s, 0, 0, s.width, sy, -w / 2, -h / 2, w, h * hip + 1 / DPR);
  for (let i = 0; i < n; i++) c.drawImage(s, i * sw, sy, Math.min(sw + 1, s.width - i * sw), s.height - sy, -w / 2 + i * w / n, h * (hip - .5), w / n + 1 / DPR, h * (1 - hip) * (1 - lift((i + .5) / n)));
}
const outer = v => Math.max(0, Math.abs(v - .5) * 2 - .2);  // wings and flippers, seen from above
const GAIT = {
  // tails of fish go from side to side, which from here looks like getting shorter and longer
  fish: (c, s, w, h, t, n) => cols(c, s, w, h, n(w), u => { const b = (1 - u) ** 2, q = Math.sin(t * 7 + u * 3); return [q * h * .035 * b, 1 - .38 * b * (.5 + .5 * q), 1]; }),
  eel: (c, s, w, h, t, n) => cols(c, s, w, h, n(w), u => [Math.sin(t * 5 + u * 7) * Math.min(h * .16, w * .05) * (1.25 - u), 1, 1]),
  glide: (c, s, w, h, t, n) => cols(c, s, w, h, n(w), u => [Math.sin(t * 5 + u * 6) * h * .06, 1, 1]),
  whale: (c, s, w, h, t, n) => cols(c, s, w, h, n(w), u => [Math.sin(t * 3.4 + u * 2) * w * .07 * (1 - u) ** 2, 1, 1]),  // tails of whales go up and down
  ray: (c, s, w, h, t, n) => rows(c, s, w, h, n(h), .5, v => { const o = outer(v), q = Math.sin(t * 3.2 - o); return [-q * w * .05 * o * o, 1, 1 - .42 * o * (.5 + .5 * q)]; }),
  turtle: (c, s, w, h, t, n) => rows(c, s, w, h, n(h), .5, v => { const o = outer(v), q = Math.sin(t * 2.8); return [q * w * .2 * o, 1, 1 - .25 * o * (.5 - .5 * q)]; }),
  fly: (c, s, w, h, t) => legs(c, s, w, h, 1, () => .3 + .3 * Math.sin(t * 6)),
  walk: (c, s, w, h, t, n) => legs(c, s, w, h, n(w), x => .2 * Math.max(0, Math.sin(t * 9 + x * 16))),
  jelly: (c, s, w, h, t, n) => { const q = Math.sin(t * 2.6); rows(c, s, w, h, n(h), 0, v => [Math.sin(t * 2.6 - v * 5) * w * .06 * v * v, 1 + .13 * q * Math.min(1, v / .4) * Math.max(0, 1 - Math.max(0, v - .4) * 1.6), 1 - .05 * q]); },
  octopus: (c, s, w, h, t, n) => { const q = .5 + .5 * Math.sin(t * 2.6); rows(c, s, w, h, n(h), 0, v => { const o = Math.max(0, v - .5) * 2; return [Math.sin(t * 2.6 - v * 6) * w * .03 * o, 1 - .42 * o * q, 1 + .12 * o * q]; }); },
  squid: (c, s, w, h, t, n) => { const q = Math.sin(t * 2.6); cols(c, s, w, h, n(w), u => [Math.sin(t * 5 + u * 9) * h * .03 * Math.max(0, u - .7) * 3, 1, 1 + .09 * q * (1 - u)]); },
  hover: (c, s, w, h, t, n) => { c.rotate(Math.sin(t * 1.5) * .06); rows(c, s, w, h, n(h), 0, v => [Math.sin(t * 2.2 - v * 3) * w * .04 * v * v, 1, 1]); },
  float: (c, s, w, h, t, n) => { c.rotate(Math.sin(t * 1.3) * .07); rows(c, s, w, h, n(h), 0, v => [Math.sin(t * 2 - v * 5) * w * .05 * v * v, 1, 1]); },
};
function draw(c, f) {
  c.save();
  c.translate(f.x, f.y);
  const born = Math.min(1, f.age * 3), bounce = born < 1 ? born * (1.7 - .7 * born) : 1;
  const calm = f.a.taps.includes("puff") ? .75 + .55 * Math.sin(Math.min(1, f.puff / .5, (2.2 - f.puff) / .25) * Math.PI / 2) * (f.puff > 0) : 1;
  const turn = Math.abs(f.face) < .12 ? .12 * f.dir : f.face;
  c.scale(turn * bounce * calm, bounce * calm);
  if (!onFloor(f)) c.rotate(clamp(f.vy / 160, -.35, .35) * (f.a.move === "jelly" || f.a.move === "hover" || f.a.move === "float" ? .3 : 1));
  GAIT[f.a.move](c, f.skin, f.w, f.h, f.phase, long => f.skins ? 90 : clamp(Math.round(long / 7), 10, 26));
  if (f.a.glow) {
    const [gx, gy, reach, colour] = f.a.glow, x = (gx - .5) * f.w, y = (gy - .5) * f.h, r = reach * f.w * (1 + .1 * Math.sin(f.age * 5));
    const shine = c.createRadialGradient(x, y, 0, x, y, r);
    shine.addColorStop(0, colour); shine.addColorStop(1, colour + "00");
    c.globalAlpha = Math.max(Math.min(1, f.glow) * .5, save.place === "deep" ? .3 : 0);
    c.globalCompositeOperation = "lighter";
    c.fillStyle = shine; c.fillRect(x - r, y - r, r * 2, r * 2);
  }
  c.restore();
}

// ---- decorations ----
/** Place a decoration on the sand; its spot is saved as fractions, so it survives turning the phone. */
function settle(p) {
  p.x = p.spot[1] * W; p.ground = sandY(p.x) + (H - sandY(p.x)) * (.12 + p.spot[2] * .72);
  dress(p);
}
async function plant(spot) {
  const a = DECOR.find(d => d.id === spot[0]), place = save.place;
  let im;
  try { im = await picture(a, 0); } catch (e) { console.error(e); return; }
  if (place !== save.place || !save.decor[place].includes(spot)) return;
  const p = { a, im, spot, phase: rnd(0, 7), age: 0, poke: 0 };
  settle(p);
  plants.push(p);
  plants.sort((q, r) => q.spot[2] - r.spot[2]);
}
function plantAt(x, y) {
  const here = save.decor[save.place], top = sandY(x) + (H - sandY(x)) * .12, spot = [chosen, clamp(x / W, 0, 1), clamp((y - top) / ((H - sandY(x)) * .72), 0, 1)];
  here.push(spot);
  while (here.length > PLANTS) uproot(plants.find(p => p.spot === here[0]) || { spot: here[0] });
  store(); pop(); splash(x, y, 5);
  return plant(spot);
}
function uproot(p) {
  const here = save.decor[save.place];
  here.splice(here.indexOf(p.spot), 1);
  if (plants.includes(p)) plants.splice(plants.indexOf(p), 1);
  store();
}
function smoke(p, n) {
  for (let i = 0; i < n; i++) bits.push({ kind: "smoke", x: p.x + p.w * (i % 3 ? -.07 : .28), y: p.ground - p.h * (i % 3 ? 1 : .8), vx: rnd(-8, 8), vy: rnd(-70, -35), r: rnd(4, 8), life: rnd(1.5, 3) });
}
function sway(c, p, dt) {
  p.age += dt; p.phase += dt * (1 + p.poke * 3); p.poke = Math.max(0, p.poke - dt * .6);
  const { w, h, phase: t, skin: s } = p, how = p.a.move, shut = Math.min(1, p.poke * 2.5), born = Math.min(1, p.age * 3), n = clamp(Math.round(h / 9), 8, 24);
  if (how === "smoke" && Math.random() < dt * 5) smoke(p, 1);
  c.save();
  c.translate(p.x, p.ground);
  c.scale(born, born * (1.5 - .5 * born));
  c.translate(0, -h / 2);
  if (how === "sway") rows(c, s, w, h, n, 1, v => [Math.sin(t * 1.3 + (1 - v) * 2) * Math.max(w * .07, h * .05) * (1 - v) ** 2 * (1 + p.poke), 1, 1]);
  else if (how === "wave") rows(c, s, w, h, n, 1, v => { const o = Math.max(0, 1 - v / .6); return [Math.sin(t * 2 + v * 6) * w * .05 * o, 1 - .25 * shut * o, 1 - .6 * shut * (o > 0)]; });
  else if (how === "open") rows(c, s, w, h, n, 1, v => [0, 1, v < .5 ? 1 - .7 * shut + .05 * Math.sin(t * 1.5) : 1]);
  else {
    if (how === "creep") c.translate(Math.sin(t * .25) * 9, 0);
    c.rotate(Math.sin(t * (how === "creep" ? 1.2 : 14)) * (how === "creep" ? .03 : .05 * p.poke));
    c.drawImage(s, -w / 2, -h / 2, w, h);
  }
  c.restore();
}

function drawBits(dt) {
  for (let i = bits.length; i--;) {
    const b = bits[i];
    b.life -= dt; b.x += b.vx * dt; b.y += b.vy * dt;
    if (b.life <= 0 || b.y < -20) { bits.splice(i, 1); continue; }
    ctx.globalAlpha = Math.min(1, b.life) * (b.kind === "ink" ? .55 : b.kind === "smoke" ? .3 : .9);
    ctx.beginPath();
    if (b.kind === "bubble") {
      b.vx *= 1 - dt * 2; b.vy -= 30 * dt;
      ctx.arc(b.x, b.y, b.r, 0, 7); ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.stroke();
    } else {
      b.r += 14 * dt;
      ctx.arc(b.x, b.y, b.r, 0, 7); ctx.fillStyle = b.kind === "smoke" ? "#8a8078" : "#2b2146"; ctx.fill();
    }
  }
  ctx.globalAlpha = 1;
}
function drawSea() {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.drawImage(back, 0, 0);
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  const light = PLACES[save.place].light;
  ctx.fillStyle = "#fff";
  if (light) for (let i = 0; i < 4; i++) {
    const x = W * (.1 + i * .26) + Math.sin(time * .3 + i * 2) * W * .05, w = W * (.05 + i % 2 * .04);
    ctx.globalAlpha = light;
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + w, 0); ctx.lineTo(x + w * 2 - W * .12, H * .8); ctx.lineTo(x - w - W * .12, H * .8); ctx.fill();
  } else for (let i = 0; i < 40; i++) {  // no sun in the deep: only white flakes sinking from above
    ctx.globalAlpha = .15 + i % 4 * .08;
    ctx.fillRect((i * 97.3 + Math.sin(time * .4 + i) * 12) % W, (i * 61.7 + time * (6 + i % 5 * 3)) % (H * .85), 2 + i % 2, 2 + i % 2);
  }
  ctx.globalAlpha = 1;
  if (!$("tray").hidden) {  // show where things can be planted
    ctx.strokeStyle = "#fff"; ctx.globalAlpha = .55 + .35 * Math.sin(time * 4); ctx.lineWidth = 4; ctx.setLineDash([2, 12]); ctx.lineCap = "round";
    ctx.beginPath(); for (let x = 0; x <= W + 20; x += 20) ctx.lineTo(x, sandY(x) + 6); ctx.stroke();
    ctx.setLineDash([]); ctx.globalAlpha = 1;
  }
}

/** Big animals swim behind small ones, so nobody is hidden. */
const bigFirst = () => [...fish].sort((a, b) => b.a.length - a.a.length);

// ---- frame loop ----
let last = 0, bigFish = null;
function frame(now) {
  const dt = Math.min(.05, (now - last) / 1000 || 0);
  last = now; time += dt;
  if ($("book").hidden && $("places").hidden) {
    drawSea();
    for (const p of plants) sway(ctx, p, dt);
    for (const f of fish) move(f, dt);
    for (let i = fish.length; i--;) if (fish[i].leaving && (fish[i].x < -fish[i].w || fish[i].x > W + fish[i].w)) fish.splice(i, 1);
    if (Math.random() < dt * .7) bits.push({ kind: "bubble", x: rnd(0, W), y: H * .86, vx: 0, vy: -50, r: rnd(3, 7), life: 6 });
    for (const f of bigFirst()) draw(ctx, f);
    drawBits(dt);
  } else if (bigFish) {
    const c = $("big").firstElementChild, g = c.getContext("2d");
    bigFish.phase += dt; bigFish.age += dt;
    bigFish.skin = bigFish.skins[Math.floor(bigFish.age / 2.5) % bigFish.skins.length];  // show each real colour in turn
    g.setTransform(DPR, 0, 0, DPR, 0, 0);
    g.clearRect(0, 0, W, H);
    draw(g, bigFish);
  }
  requestAnimationFrame(frame);
}

// ---- taps ----
sea.addEventListener("pointerdown", e => {
  if (e.button) return;
  const x = e.clientX, y = e.clientY;
  const hit = bigFirst().reverse().find(f => !f.leaving && ((x - f.x) / Math.max(f.w * .45, 26)) ** 2 + ((y - f.y) / Math.max(f.h * .45, 26)) ** 2 < 1);
  const over = k => [...plants].reverse().find(p => ((x - p.x) / Math.max(p.w * k, 22)) ** 2 + ((y - p.ground + p.h / 2) / Math.max(p.h * k, 22)) ** 2 < 1);
  if (!$("tray").hidden && y > sandY(x) - 6) {  // decorating: plant on the sand, or pull out what is there
    const old = over(.36);
    if (old) { uproot(old); swish(); splash(x, y, 7); } else plantAt(x, y);
  } else if (hit) react(hit);
  else if (over(.42)) { const p = over(.42); p.poke = 1; swish(); if (p.a.move === "smoke") smoke(p, 16); else splash(p.x, p.ground - p.h * .7, 4); }
  else add(x, y);
});
$("limit").onclick = () => {
  save.limit = LIMITS[(LIMITS.indexOf(save.limit) + 1) % LIMITS.length];
  store(); trim(); labels(); pop();
};
$("sound").onclick = () => { save.sound = !save.sound; store(); labels(); pop(); };

// ---- choosing a place, and what to plant there ----
let chosen;
function thumb(id, w, h) {
  const c = document.createElement("canvas"), b = c.getContext("2d");
  c.width = w * 2; c.height = h * 2;
  b.scale(2, 2);
  paint(b, id, w, h);
  return c;
}
function sticker(a) {
  const im = new Image();
  im.src = file(a); im.alt = ""; im.loading = "lazy";
  return im;
}
function choose(id) {
  chosen = id;
  for (const b of $("tray").children) b.setAttribute("aria-pressed", b.dataset.id === id);
}
function enter(id) {
  save.place = id;
  store();
  fish.length = bits.length = plants.length = 0;
  resize();
  save.decor[id].forEach(plant);
  $("placeBtn").replaceChildren(thumb(id, 56, 56), sticker(ANIMALS.find(a => a.id === PLACES[id].icon)));
  $("tray").replaceChildren(...DECOR.filter(a => a.places.includes(id)).map(a => {
    const b = document.createElement("button");
    b.dataset.id = a.id; b.setAttribute("aria-label", a.name);
    b.append(sticker(a));
    b.onclick = () => { choose(a.id); pop(); };
    return b;
  }));
  choose($("tray").firstElementChild.dataset.id);
  $("tray").scrollLeft = 0;
  labels();
}
$("placeBtn").onclick = () => {
  $("cards").replaceChildren(...Object.entries(PLACES).map(([id, p]) => {
    const b = document.createElement("button"), name = document.createElement("span");
    name.textContent = p.name;
    b.setAttribute("aria-pressed", id === save.place);
    b.append(thumb(id, 200, 150), sticker(ANIMALS.find(a => a.id === p.icon)), name);
    b.onclick = () => { if (id !== save.place) enter(id); $("places").hidden = true; chime([392, 523, 659]); };
    return b;
  }));
  $("places").hidden = false;
  pop();
};
$("placesClose").onclick = goBack;
$("plantBtn").onclick = () => {
  $("tray").hidden = !$("tray").hidden;
  $("plantBtn").setAttribute("aria-pressed", !$("tray").hidden);
  pop();
};

// ---- sticker book ----
const PAGES = { all: null, fish: "ocellaris-clownfish", fresh: "koi", shark: "great-white-shark", mammal: "bottlenose-dolphin", reptile: "green-turtle", crab: "sally-lightfoot-crab", octopus: "common-octopus", jelly: "moon-jelly" };
function labels() {
  $("limit").lastElementChild.textContent = save.limit;
  $("bookBtn").lastElementChild.textContent = save.found.size;
  $("sound").setAttribute("aria-pressed", save.sound);
  $("onlyBtn").setAttribute("aria-pressed", save.only[save.place].length > 0);
  $("any").setAttribute("aria-pressed", !save.only[save.place].length);
}
function flyToBook(a, x, y) {
  const im = new Image(), to = $("bookBtn").getBoundingClientRect();
  im.className = "fly"; im.alt = ""; im.src = file(a);
  document.body.append(im);
  const at = (px, py, s) => `translate(${px - 60}px,${py - 60}px) scale(${s})`;
  im.animate([{ transform: at(x, y, .6) }, { transform: at(x, y - 40, 1.4), offset: .35 }, { transform: at(to.x + to.width / 2, to.y + to.height / 2, .2) }], { duration: 1100, easing: "ease-in-out" })
    .onfinish = () => {
      im.remove(); labels();
      $("bookBtn").classList.remove("bump"); void $("bookBtn").offsetWidth; $("bookBtn").classList.add("bump");
    };
}
/** The sticker book, or with picking the same stickers of this place only, to choose who may come. */
function openBook(page = "all", picking = false) {
  const newest = [...save.found].reverse(), rank = a => picking && save.only[save.place].includes(a.id) ? -1 : save.found.has(a.id) ? newest.indexOf(a.id) : Infinity;
  const stock = ANIMALS.filter(a => !picking || a.places.includes(save.place));
  const shown = stock.filter(a => page === "all" || a.page === page).map(a => [a, rank(a)]).sort((p, q) => p[1] === q[1] ? 0 : p[1] - q[1]);
  $("tabs").replaceChildren(...Object.entries(PAGES).filter(([id]) => id === "all" || stock.some(a => a.page === id)).map(([id, icon]) => {
    const b = document.createElement("button");
    b.setAttribute("aria-label", id === "all" ? "Everything, newest first" : id); b.setAttribute("aria-pressed", id === page);
    if (icon) b.append(sticker(ANIMALS.find(a => a.id === icon))); else b.append($("bookBtn").firstElementChild.cloneNode(true));
    b.onclick = () => { openBook(id, picking); pop(); };
    return b;
  }));
  $("grid").replaceChildren(...shown.map(([a]) => {
    const b = document.createElement("button"), known = save.found.has(a.id);
    b.classList.toggle("unknown", !known);
    b.setAttribute("aria-label", known ? a.name : "Not found yet");
    b.disabled = !known;
    b.append(sticker(a));
    if (picking && known) b.setAttribute("aria-pressed", save.only[save.place].includes(a.id));
    b.onclick = () => {
      if (!picking) return showBig(a);
      const on = !save.only[save.place].includes(a.id);
      save.only[save.place] = on ? [...save.only[save.place], a.id] : save.only[save.place].filter(id => id !== a.id);
      b.setAttribute("aria-pressed", on);
      const only = save.only[save.place];
      if (only.length) for (const f of fish) if (!only.includes(f.a.id)) f.leaving = true;
      store(); labels(); pop();
    };
    return b;
  }));
  $("any").hidden = !picking;
  $("book").classList.toggle("picking", picking);
  $("book").setAttribute("aria-label", picking ? "Choose which animals come" : "Sticker book");
  $("book").hidden = false; $("book").scrollTop = 0;
}
const LABELS = { en: ["Latin name", "Habitat", "Food", "Fun fact"], id: ["Nama Latin", "Habitat", "Makanan", "Fakta seru"] };
function tell(a) {
  const { latin, [save.lang]: [name, ...rest] } = a.info;
  $("card").lang = save.lang;
  $("animal").textContent = name;
  $("card").children[1].replaceChildren(...[latin, ...rest].flatMap((text, i) => {
    const dt = document.createElement("dt"), dd = document.createElement("dd");
    dt.textContent = LABELS[save.lang][i]; dd.textContent = text;
    if (!i) { dd.lang = "la"; dd.style.fontStyle = "italic"; }
    return [dt, dd];
  }));
  $("lang").textContent = save.lang === "en" ? "ID" : "EN";
  $("lang").setAttribute("aria-label", save.lang === "en" ? "Baca dalam bahasa Indonesia" : "Read in English");
}
$("lang").onclick = () => { save.lang = save.lang === "en" ? "id" : "en"; store(); tell(bigFish.a); pop(); };
async function showBig(a) {
  let skins;
  try { skins = await Promise.all(a.forms.map((_, n) => picture(a, n))); } catch (e) { console.error(e); return; }
  const c = $("big").firstElementChild;
  c.width = W * DPR; c.height = H * DPR;
  const wide = W > H;  // the text is beside the animal, or under it
  bigFish = make(a, skins[0], W * (wide ? .22 : .5), H * (wide ? .5 : .24));
  const k = Math.min(W * (wide ? .38 : .78) / a.w, H * (wide ? .7 : .28) / a.h);
  Object.assign(bigFish, { w: a.w * k, h: a.h * k, dir: 1, face: 1, skin: skins[0], skins });
  tell(a);
  $("big").hidden = false; $("card").scrollTop = 0;
  pop();
}
function closeBig() { $("big").hidden = true; bigFish = null; }
/** Also called by the Android back button. Returns false when there is nothing left to close. */
function goBack() {
  if (bigFish) closeBig();
  else if (!$("book").hidden) $("book").hidden = true;
  else if (!$("places").hidden) $("places").hidden = true;
  else if (!$("tray").hidden) $("plantBtn").click();
  else return false;
  return true;
}
$("bookBtn").onclick = () => openBook();
$("onlyBtn").onclick = () => { openBook("all", true); pop(); };
$("any").onclick = () => { save.only[save.place] = []; store(); labels(); openBook("all", true); pop(); };
$("close").onclick = () => { closeBig(); $("book").hidden = true; };
$("bigClose").onclick = $("big").firstElementChild.onclick = closeBig;
addEventListener("keydown", e => { if (e.key === "Escape") goBack(); });

addEventListener("resize", () => { resize(); if (bigFish) showBig(bigFish.a); });
addEventListener("contextmenu", e => e.preventDefault());
document.addEventListener("visibilitychange", () => document.hidden ? ac?.suspend() : ac?.resume());
enter(save.place); labels(); requestAnimationFrame(frame);
