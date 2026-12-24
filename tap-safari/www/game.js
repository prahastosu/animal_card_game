"use strict";
const $ = id => document.getElementById(id);
const LIMITS = [5, 10, 20, 30, 40], NEW_BOOST = 15, PLANTS = 24;
const rnd = (a, b) => a + Math.random() * (b - a);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// ---- places ----
// sky = colours from top to horizon; start = decorations already there on the first visit: [id, across, how far to the front]
const PLACES = {
  savanna: { name: "Savanna", icon: "lion", sky: ["#ffb56b", "#ffe3a3"], hills: ["#d9a86a", "#cf9a55"], ground: ["#e8c46a", "#c99a45"], speck: "#b98a3e",
    start: [["umbrella-thorn-acacia", .16, 0], ["baobab", .85, .04], ["termite-mound", .55, .12], ["savanna-grass", .3, .5], ["savanna-grass", .9, .75], ["rock", .1, .85]] },
  river: { name: "River", icon: "hippopotamus", sky: ["#8fd3f0", "#e3f6f2"], hills: ["#9cc98a", "#86b974"], ground: ["#a9cc6b", "#7fae55"], speck: "#6d9a48", water: ["#6cc4dc", "#2f8db4"],
    start: [["willow", .84, 0], ["papyrus", .12, .1], ["green-grass", .5, .2], ["bulrush", .2, .46], ["bulrush", .9, .5]] },
  jungle: { name: "Rainforest", icon: "bornean-orangutan", sky: ["#5fae78", "#c3e6a4"], hills: ["#4f9a5c", "#3f8650"], ground: ["#6a9a48", "#44702f"], speck: "#38602a",
    start: [["coconut-palm", .1, 0], ["tree-fern", .9, .05], ["banana-plant", .64, .1], ["fern", .3, .45], ["fern", .85, .8], ["pineapple-plant", .12, .85]] },
  desert: { name: "Desert", icon: "dromedary-camel", sky: ["#6fc3ea", "#fdeec4"], hills: ["#eec27a", "#e5b466"], ground: ["#f3d596", "#dba95c"], speck: "#c8924a",
    start: [["saguaro-cactus", .14, 0], ["rock", .82, .08], ["agave", .5, .3], ["welwitschia", .8, .7]] },
  bush: { name: "Australian bush", icon: "red-kangaroo", sky: ["#5fb4e6", "#ffe1bd"], hills: ["#c97a4c", "#b9683c"], ground: ["#dc9458", "#b5642f"], speck: "#94501f",
    start: [["eucalyptus", .15, 0], ["red-rock", .75, .02], ["grass-tree", .5, .2], ["cycad", .85, .7]] },
  forest: { name: "Northern forest", icon: "brown-bear", sky: ["#9fd8ee", "#eef6dc"], hills: ["#6fa37a", "#5b9068"], ground: ["#8dbb5c", "#5d8c3c"], speck: "#4d7832",
    start: [["spruce", .1, 0], ["oak", .82, .04], ["spruce", .34, .03], ["fallen-log", .6, .35], ["fly-agaric", .16, .75], ["fern", .88, .8]] },
  mountain: { name: "Mountains", icon: "giant-panda", sky: ["#6db7ea", "#e2f1f7"], hills: ["#93a9a0", "#7fa07c"], ground: ["#9fbf74", "#6d9150"], speck: "#5c7c44",
    start: [["mountain-peak", .8, 0], ["snowy-spruce", .12, .02], ["bamboo", .42, .04], ["rock", .85, .4], ["heather", .14, .55], ["heather", .8, .9]] },
  steppe: { name: "Grassland", icon: "american-bison", sky: ["#7cc6ee", "#f2f6d4"], hills: ["#b8c976", "#a9be64"], ground: ["#c3cf6c", "#8fa845"], speck: "#76903a",
    start: [["savanna-grass", .12, .05], ["green-grass", .85, .12], ["coneflower", .7, .3], ["poppy", .14, .6], ["savanna-grass", .9, .7], ["daisy", .4, .95]] },
  arctic: { name: "Arctic", icon: "polar-bear", sky: ["#6f9fd8", "#e6f2fa"], hills: ["#c9deec", "#dbe9f2"], ground: ["#f4f9fc", "#d3e4ee"], speck: "#b9d0de", water: ["#6fb6d6", "#2f7ba6"], shore: "#e9f4fa",
    start: [["ice-block", .1, 0], ["snow-heap", .72, .05], ["ice-block", .9, .16], ["cotton-grass", .2, .36], ["rock", .6, .1]] },
  antarctic: { name: "Antarctica", icon: "emperor-penguin", sky: ["#8ec6ee", "#fdf1ee"], hills: ["#bcd8ea", "#d3e6f1"], ground: ["#ffffff", "#dbe9f3"], speck: "#c3d7e5", water: ["#5aaed4", "#1f6c9c"], shore: "#e9f4fa",
    start: [["ice-block", .16, 0], ["snow-heap", .55, .04], ["ice-block", .88, .06], ["snow-heap", .85, .42]] },
  coast: { name: "Seashore", icon: "atlantic-puffin", sky: ["#6cc6f0", "#e8f7f4"], hills: ["#a3c98b", "#8fbb78"], ground: ["#f6dfa4", "#e8c57e"], speck: "#d0a860", water: ["#5cc9d6", "#1f8fb6"], shore: "#fdf6e0",
    start: [["sea-cliff", .86, 0], ["coconut-palm", .14, .02], ["marram-grass", .62, .1], ["driftwood", .3, .38], ["marram-grass", .92, .4]] },
  // a garden seen from close by, so that insects are big enough to tap
  garden: { name: "Garden", icon: "seven-spot-ladybird", zoom: 2.1, sky: ["#8fd6f4", "#f4fbe0"], hills: ["#9fd07a", "#88c263"], ground: ["#8ccb58", "#5b9a37"], speck: "#4b842c",
    start: [["sunflower", .12, 0], ["lavender", .88, .05], ["iris", .5, .04], ["daisy", .84, .45], ["poppy", .14, .55], ["pansy", .88, .92]] },
  night: { name: "Night", icon: "eurasian-eagle-owl", sky: ["#2a3a78", "#7d8fcb"], hills: ["#51689c", "#466092"], ground: ["#5f8a8c", "#3b6270"], speck: "#2f5262",
    start: [["oak", .86, 0], ["spruce", .1, .02], ["moonflower", .62, .12], ["glowing-mushrooms", .16, .5], ["fern", .88, .72], ["fallen-log", .45, .9]] },
  cave: { name: "Cave", icon: "bumblebee-bat", sky: ["#5d4c5e", "#9c8088"], hills: ["#8a7078", "#7d656e"], ground: ["#b09a92", "#857069"], speck: "#6d5a56", water: ["#5fc0c4", "#2a7f96"], shore: "#cbb8ac",
    start: [["stone-column", .88, 0], ["stalagmite", .12, .03], ["amethyst-crystals", .58, .1], ["stalagmite", .3, .3], ["amethyst-crystals", .92, .4]] },
  farm: { name: "Farm", icon: "cow", sky: ["#7fcdf2", "#fdf4d2"], hills: ["#a9cf6a", "#93bf58"], ground: ["#a4cf5e", "#6fa03c"], speck: "#5c8a32",
    start: [["barn", .84, 0], ["apple-tree", .12, .04], ["wooden-fence", .46, .06], ["corn", .1, .42], ["hay-bale", .88, .48], ["pumpkin", .14, .9]] },
  city: { name: "City", icon: "cat", sky: ["#8ccbee", "#fdeedd"], hills: ["#97c57a", "#82b368"], ground: ["#ddd3c6", "#b5a898"], speck: "#9c8f80",
    start: [["house", .84, 0], ["street-lamp", .3, .08], ["oak", .1, .02], ["park-bench", .52, .14], ["fire-hydrant", .9, .5], ["pansy", .12, .8]] },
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
    limit: LIMITS.includes(s?.limit) ? s.limit : 10,
    sound: s?.sound !== false,
    lang: ["en", "id"].includes(s?.lang) ? s.lang : /^(id|in)\b/.test(navigator.language) ? "id" : "en",
    place: Object.keys(PLACES).includes(s?.place) ? s.place : "savanna",
    decor: Object.fromEntries(Object.entries(PLACES).map(([id, p]) => [id, (Array.isArray(s?.decor?.[id]) ? s.decor[id] : p.start)
      .filter(d => Array.isArray(d) && DECOR.some(a => a.id === d[0] && a.places.includes(id)) && d[1] >= 0 && d[1] <= 1 && d[2] >= 0 && d[2] <= 1).slice(-PLANTS)])),
  };
}
let stored = null;
try { stored = localStorage.getItem("tapsafari"); } catch { /* storage blocked: play without saving */ }
const save = readSave(stored);
function store() {
  try { localStorage.setItem("tapsafari", JSON.stringify({ found: [...save.found], only: save.only, limit: save.limit, sound: save.sound, lang: save.lang, place: save.place, decor: save.decor })); } catch { /* same */ }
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
const often = (n, gap, f) => { for (let i = 0; i < n; i++) f(i * gap, i); };
// toy versions of the animals' voices; k is higher for smaller animals
const VOICES = {
  roar: k => { tone(130 * k, 55 * k, 0, .9, .16, "sawtooth"); tone(95 * k, 48 * k, .05, 1, .12, "square"); },
  hum: k => tone(150 * k, 105 * k, 0, .6, .22, "triangle"),
  trumpet: k => { tone(330 * k, 620 * k, 0, .22, .09, "sawtooth"); tone(620 * k, 480 * k, .2, .5, .09, "sawtooth"); },
  howl: () => { tone(300, 560, 0, .5, .15); tone(560, 330, .48, .9, .15); },
  laugh: k => often(5, .11, (t, i) => tone((i % 2 ? 420 : 620) * k, (i % 2 ? 620 : 400) * k, t, .1, .1, "triangle")),
  hoo: k => often(4, .17, (t, i) => tone((230 + i * 45) * k, (330 + i * 50) * k, t, .16, .16, "triangle")),
  hoot: () => often(3, .28, t => tone(330, 290, t, .24, .18)),
  squeak: k => often(2, .13, t => tone(900 * k, 1500 * k, t, .09, .09)),
  tweet: k => often(4, .1, (t, i) => tone((1500 + i % 2 * 500) * k, (2100 - i % 2 * 300) * k, t, .08, .08)),
  quack: () => often(2, .2, t => tone(430, 260, t, .16, .1, "sawtooth")),
  croak: k => often(6, .05, t => tone(210 * k, 150 * k, t, .045, .13, "square")),
  rattle: () => often(9, .045, t => tone(1900, 900, t, .03, .07, "square")),
  moo: k => { tone(170 * k, 210 * k, 0, .25, .13, "sawtooth"); tone(210 * k, 115 * k, .24, .8, .13, "sawtooth"); },
  baa: k => often(7, .075, (t, i) => tone((i % 2 ? 390 : 440) * k, (i % 2 ? 440 : 380) * k, t, .08, .08, "sawtooth")),
  oink: k => often(3, .2, t => { tone(190 * k, 330 * k, t, .08, .1, "sawtooth"); tone(330 * k, 150 * k, t + .07, .09, .1, "square"); }),
  bark: k => often(2, .26, t => { tone(480 * k, 210 * k, t, .13, .16, "sawtooth"); tone(240 * k, 120 * k, t, .1, .1, "square"); }),
  meow: k => { tone(480 * k, 860 * k, 0, .22, .13, "triangle"); tone(860 * k, 430 * k, .2, .45, .15, "triangle"); },
  crow: () => [[520, 700, 0, .12], [700, 760, .15, .1], [640, 980, .28, .2], [980, 560, .47, .6]].forEach(([a, b, t, len]) => tone(a, b, t, len, .07, "sawtooth")),
  hiss: () => often(14, .03, t => tone(rnd(3200, 5200), rnd(3200, 5200), t, .04, .035, "sawtooth")),
};
const speak = a => a.voice ? VOICES[a.voice](clamp(a.length ** -.2, .75, 1.6)) : swish();
addEventListener("pointerdown", () => {
  ac ||= new (window.AudioContext || window.webkitAudioContext)();
  if (ac.state === "suspended") ac.resume();
}, true);

const herd = [], plants = [], bits = [], pictures = {};

// ---- land ----
const land = $("land"), ctx = land.getContext("2d"), back = document.createElement("canvas");
let W, H, DPR, time = 0;
const HORIZON = .42, SHORE = .7;  // parts of the screen height; the shore is where the river starts
const front = depth => H * (HORIZON + .06 + depth * .5);  // where something stands: depth 0 at the back, 1 in front
/** What makes each place look like itself, drawn behind the hills. */
const sun = (b, w, h, x, y, r, colour) => { for (const [k, a] of [[1.7, "33"], [1.3, "55"], [1, "ff"]]) { b.fillStyle = colour + a; b.beginPath(); b.arc(w * x, h * y, Math.min(w, h) * r * k, 0, 7); b.fill(); } };
const clouds = (b, w, h, spots) => { b.fillStyle = "#ffffffcc"; for (const [x, y, k] of spots) for (const [dx, dy, r] of [[-1.3, .2, .7], [0, -.2, 1], [1.2, .15, .8]]) { b.beginPath(); b.ellipse(w * x + dx * 26 * k, h * y + dy * 18 * k, r * 28 * k, r * 17 * k, 0, 0, 7); b.fill(); } };
const treeline = (b, w, h, colour, y, n, shape) => { b.fillStyle = colour; for (let i = 0; i < n; i++) shape((i + .5) / n * w, h * (y + (i * 7 % 5) * .006), w / n * (1 + i * 3 % 4 * .12)); };
/** Mountains with snow on top: [across, height of the top, half width]. */
const peaks = (b, w, h, rock, snow, tops) => { for (const [x, y, r] of tops) for (const [colour, k] of [[rock, 1], [snow, .32]]) { const d = (.43 - y) * k; b.fillStyle = colour; b.beginPath(); b.moveTo(w * x, h * y); b.lineTo(w * (x + r * k), h * (y + d)); if (k < 1) b.lineTo(w * (x + r * .1), h * (y + d * .7)), b.lineTo(w * x, h * (y + d * 1.1)), b.lineTo(w * (x - r * .12), h * (y + d * .7)); b.lineTo(w * (x - r * k), h * (y + d)); b.fill(); } };
const SCENERY = {
  savanna(b, w, h) {
    sun(b, w, h, .68, .25, .13, "#ff8a4c");
    treeline(b, w, h, "#b9854a88", .385, 5, (x, y, r) => { b.beginPath(); b.ellipse(x, y - r * .3, r * .42, r * .09, 0, 0, 7); b.fill(); b.fillRect(x - r * .03, y - r * .3, r * .06, r * .5); });
  },
  river(b, w, h) { sun(b, w, h, .2, .16, .07, "#fff3b0"); clouds(b, w, h, [[.7, .14, 1], [.42, .24, .7]]); },
  jungle(b, w, h) {
    treeline(b, w, h, "#4f9a5c77", .3, 7, (x, y, r) => { b.beginPath(); b.ellipse(x, y, r * .75, r * .5, 0, 0, 7); b.fill(); b.fillRect(x - r * .08, y, r * .16, h * .2); });
    b.fillStyle = "#2f6e3f";
    for (let i = 0; i < 14; i++) { b.beginPath(); b.ellipse(w * i / 13, 0, w * .07, h * (.05 + i * 5 % 4 * .014), 0, 0, 7); b.fill(); }
  },
  desert(b, w, h) { sun(b, w, h, .28, .17, .08, "#ffe27a"); },
  bush(b, w, h) { sun(b, w, h, .72, .15, .07, "#fff0a8"); b.fillStyle = "#c2603a99"; b.beginPath(); b.ellipse(w * .32, h * .42, w * .26, h * .1, 0, Math.PI, 0); b.fill(); },
  forest(b, w, h) {
    clouds(b, w, h, [[.25, .15, .9], [.75, .1, .8]]);
    b.fillStyle = "#a9bfd0"; b.beginPath(); b.moveTo(0, h * .42); [[.18, .22], [.36, .36], [.58, .18], [.8, .34], [1, .25]].forEach(([x, y]) => b.lineTo(w * x, h * y)); b.lineTo(w, h * .42); b.fill();
    treeline(b, w, h, "#5b906899", .4, 14, (x, y, r) => { b.beginPath(); b.moveTo(x, y - r * 1.5); b.lineTo(x + r * .45, y); b.lineTo(x - r * .45, y); b.fill(); });
  },
  mountain(b, w, h) {
    clouds(b, w, h, [[.7, .1, .9], [.35, .17, .7]]);
    peaks(b, w, h, "#8fa8bd", "#ffffff", [[.02, .27, .2], [.3, .16, .26], [.62, .22, .24], [.95, .14, .28]]);
  },
  steppe(b, w, h) { sun(b, w, h, .24, .18, .08, "#fff0a0"); clouds(b, w, h, [[.7, .12, 1.1], [.45, .25, .8], [.92, .28, .6]]); },
  arctic(b, w, h) {
    for (const [y, colour] of [[.13, "#8ff0c455"], [.19, "#7ad9e84a"], [.08, "#c0a8f044"]]) { b.strokeStyle = colour; b.lineWidth = h * .055; b.beginPath(); for (let i = 0; i <= 30; i++) b.lineTo(w * i / 30, h * (y + Math.sin(i / 4 + y * 30) * .025)); b.stroke(); }
    peaks(b, w, h, "#a9c3d9", "#f6fbff", [[.12, .32, .2], [.45, .29, .26], [.85, .31, .24]]);
  },
  antarctic(b, w, h) { sun(b, w, h, .75, .2, .06, "#fff6cf"); peaks(b, w, h, "#9fc4dd", "#ffffff", [[.2, .26, .3], [.6, .31, .22], [.95, .24, .26]]); },
  coast(b, w, h) { sun(b, w, h, .24, .15, .07, "#fff0a0"); clouds(b, w, h, [[.68, .12, 1], [.4, .23, .6]]); b.fillStyle = "#3fa7c6"; b.fillRect(0, h * .365, w, h * .1); },
  garden(b, w, h) {
    sun(b, w, h, .76, .15, .08, "#fff0a0"); clouds(b, w, h, [[.3, .13, .9]]);
    b.fillStyle = "#ffffffd9";
    for (let i = 0; i < 12; i++) { const x = w * (i + .5) / 12, r = w * .028; b.beginPath(); b.moveTo(x - r, h * .43); b.lineTo(x - r, h * .3); b.lineTo(x, h * .3 - r); b.lineTo(x + r, h * .3); b.lineTo(x + r, h * .43); b.fill(); }
    b.fillRect(0, h * .325, w, h * .014); b.fillRect(0, h * .375, w, h * .014);
  },
  night(b, w, h) {
    b.fillStyle = "#fff8d8";
    for (let i = 0; i < 46; i++) { b.globalAlpha = .4 + i % 4 * .18; b.beginPath(); b.arc((i * 89 + 31) % 211 / 211 * w, (i * 53 + 17) % 97 / 97 * h * .33, 1 + i % 3 * .7, 0, 7); b.fill(); }
    b.globalAlpha = 1;
    sun(b, w, h, .7, .19, .09, "#fff3c4");
    b.fillStyle = "#e8d9a0"; for (const [x, y, r] of [[-.03, -.02, .02], [.03, .03, .014], [.02, -.035, .01]]) { b.beginPath(); b.arc(w * .7 + Math.min(w, h) * x, h * .19 + Math.min(w, h) * y, Math.min(w, h) * r, 0, 7); b.fill(); }
    treeline(b, w, h, "#40568acc", .4, 11, (x, y, r) => { b.beginPath(); b.moveTo(x, y - r * 1.4); b.lineTo(x + r * .5, y); b.lineTo(x - r * .5, y); b.fill(); });
  },
  cave(b, w, h) {
    // the way out, with daylight falling in
    b.fillStyle = "#fff6d822"; b.beginPath(); b.moveTo(w * .56, h * .2); b.lineTo(w * .8, h * .2); b.lineTo(w * .62, h * .7); b.lineTo(w * .1, h * .7); b.fill();
    b.fillStyle = "#cdeaf0"; b.beginPath(); b.ellipse(w * .68, h * .24, w * .13, h * .075, -.2, 0, 7); b.fill();
    b.fillStyle = "#8fbf84"; b.beginPath(); b.ellipse(w * .68, h * .29, w * .1, h * .025, -.2, 0, 7); b.fill();
    b.fillStyle = "#a9f3ff"; for (let i = 0; i < 26; i++) { b.beginPath(); b.arc((i * 67 + 11) % 173 / 173 * w * .5, h * (.1 + (i * 41 + 5) % 89 / 89 * .2), 1.2 + i % 3 * .6, 0, 7); b.fill(); }
    for (const [n, colour, long] of [[9, "#6f5a68", .2], [13, "#4a3b4b", .12]]) {
      b.fillStyle = colour;
      for (let i = 0; i < n; i++) { const x = w * (i + .5) / n, r = w / n * .56, y = h * (.04 + (i * 5 % 7) / 7 * long); b.beginPath(); b.moveTo(x - r, 0); b.quadraticCurveTo(x - r * .2, y * .5, x, y); b.quadraticCurveTo(x + r * .2, y * .5, x + r, 0); b.fill(); }
    }
  },
  farm(b, w, h) {
    sun(b, w, h, .22, .17, .08, "#ffe88a"); clouds(b, w, h, [[.66, .12, 1.1], [.4, .24, .7], [.95, .25, .7]]);
    // fields on the far hill, and a windmill
    ["#e3cf6a", "#8fbf58", "#cdb25a", "#a6cc68", "#e3cf6a", "#8fbf58"].forEach((c, i) => { b.fillStyle = c; b.beginPath(); b.moveTo(w * (.5 + (i - 3) * .06), h * .32); b.lineTo(w * (.5 + (i - 2) * .06), h * .32); b.lineTo(w * (.5 + (i - 2) * .24), h * .46); b.lineTo(w * (.5 + (i - 3) * .24), h * .46); b.fill(); });
    const r = Math.min(w, h) * .11, x = w * .56, y = h * .25;
    b.fillStyle = "#f6efe2"; b.beginPath(); b.moveTo(x - r * .24, y); b.lineTo(x + r * .24, y); b.lineTo(x + r * .42, h * .36); b.lineTo(x - r * .42, h * .36); b.fill();
    b.fillStyle = "#b8503c"; b.beginPath(); b.arc(x, y, r * .27, Math.PI, 0); b.fill();
    b.strokeStyle = "#8a6a50"; b.lineWidth = r * .1; for (let i = 0; i < 4; i++) { const a = .5 + i * Math.PI / 2; b.beginPath(); b.moveTo(x, y); b.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); b.stroke(); b.fillStyle = "#ffffffcc"; b.save(); b.translate(x, y); b.rotate(a); b.fillRect(r * .3, 0, r * .7, r * .24); b.restore(); }
  },
  city(b, w, h) {
    sun(b, w, h, .24, .15, .07, "#fff0a0"); clouds(b, w, h, [[.62, .1, 1], [.9, .2, .7]]);
    // two rows of towers with windows
    for (const [n, top, colour, pane] of [[7, .15, "#a9c0d6", "#c9dbea"], [6, .24, "#7f9cba", "#ffe9a8"]]) for (let i = 0; i < n; i++) {
      const s = w / n, x = i * s + s * .08, y = h * (top + (i * 5 % 7) * .015), wide = s * .84;
      b.fillStyle = colour; b.fillRect(x, y, wide, h * .5 - y);
      b.fillStyle = pane; for (let q = y + s * .15; q < h * .42; q += s * .27) for (let k = 0; k < 3; k++) if ((i * 3 + k * 5 + Math.round(q / s * 4)) % 4) b.fillRect(x + wide * (.16 + k * .26), q, wide * .16, s * .14);
    }
  },
};
function paint(b, id, w, h) {
  const p = PLACES[id], shade = (colours, y0, y1) => { const g = b.createLinearGradient(0, y0, 0, y1); colours.forEach((c, i) => g.addColorStop(i, c)); return g; };
  b.fillStyle = shade(p.sky, 0, h * HORIZON); b.fillRect(0, 0, w, h);
  SCENERY[id](b, w, h);
  const hill = (colour, y) => {
    b.fillStyle = colour; b.beginPath(); b.moveTo(0, h);
    for (let i = 0; i <= 40; i++) b.lineTo(w * i / 40, y(i / 40));
    b.lineTo(w, h); b.fill();
  };
  hill(p.hills[0], x => h * (.385 + Math.sin(x * 7) * .02));
  hill(p.hills[1], x => h * (.41 + Math.sin(x * 5 + 2) * .015));
  hill(shade(p.ground, h * HORIZON, h), x => h * (HORIZON + .01 + Math.sin(x * 6 + 1) * .006));
  b.fillStyle = p.speck;
  for (let i = 0; i < w / 7; i++) { const d = i * 53 % 100 / 100; b.beginPath(); b.ellipse(i * 97 % w, h * (.47 + d * .52), h * .003 * (1 + d * 2), h * .0015 * (1 + d), 0, 0, 7); b.fill(); }
  if (p.water) {
    hill(p.shore || "#d9c48a", x => h * (SHORE - .018 + Math.sin(x * 6) * .008));
    hill(shade(p.water, h * SHORE, h), x => h * (SHORE + Math.sin(x * 6) * .008));
  }
}
function resize() {
  const oldW = W, oldH = H;
  W = innerWidth; H = innerHeight; DPR = Math.min(devicePixelRatio || 1, 2);
  land.width = back.width = W * DPR; land.height = back.height = H * DPR;
  const b = back.getContext("2d");
  b.scale(DPR, DPR);
  paint(b, save.place, W, H);
  for (const f of oldW ? herd : []) { f.x *= W / oldW; f.y *= H / oldH; f.foot *= H / oldH; dress(f); }
  plants.forEach(settle);
}

// ---- animals ----
const SPEED = { walk: [16, 34], run: [95, 150], hop: [45, 80], waddle: [10, 20], slither: [16, 28], stay: [0, 0], swim: [14, 28], fly: [45, 75], flutter: [25, 45], wing: [60, 100], glide: [40, 70], climb: [0, 0], hang: [0, 0], perch: [0, 0] };
const zone = f => ({ swim: "water", fly: "sky", flutter: "sky", wing: "sky", glide: "sky", climb: "tree", hang: "tree", perch: "tree" })[f.a.move] || "ground";
const file = (a, form = 0) => { const src = `art/${a.id}-${form}.webp`; return window.ART?.[src] || src; };  // ART: see web.py
function picture(a, form) {
  const src = file(a, form);
  return pictures[src] ||= new Promise((ok, no) => {
    const im = new Image();
    im.onload = () => ok(im);
    im.onerror = () => { delete pictures[src]; no(new Error(`missing picture ${src}`)); };
    im.src = src;
  });
}
/** Every animal of a species is the same size. True scale cannot fit (an elephant is 300 frogs long),
 *  so lengths are squeezed: longer animals are always drawn longer, but 10 times the length shows as twice as long. */
function dress(f) {
  const k = clamp(Math.min(W, H) * .27, 84, 210) * (PLACES[save.place].zoom || 1) * f.a.length ** .3 / Math.max(f.im.width, f.im.height);  // every form has its own outline
  f.w = f.im.width * k; f.h = f.im.height * k;
  f.skin = document.createElement("canvas");
  f.skin.width = Math.ceil(f.w * DPR); f.skin.height = Math.ceil(f.h * DPR);
  f.skin.getContext("2d").drawImage(f.im, 0, 0, f.skin.width, f.skin.height);
}
/** Highest and lowest place for the feet (ground, water) or the middle (sky, trees). */
function range(f) {
  const wet = PLACES[save.place].water;
  return { ground: [H * .5, H * (wet ? SHORE - .01 : .975)], water: [H * (SHORE + .06), H * .965], sky: [Math.min(f.h / 2 + 70, H * .3), H * .42], tree: [Math.min(f.h / 2 + 76, H * .3), H * .44] }[zone(f)];
}
function make(a, im, x, y) {
  const f = {
    a, im, x, y, age: 0, phase: rnd(0, 7), dart: 0, shake: 0, curl: 0, high: 0, pace: 1, going: true, fall: 0,
    dir: Math.random() < .5 ? -1 : 1, leaving: false,
    speed: rnd(...SPEED[a.move]), beat: clamp(a.length ** -.15, .6, 1.7),  // small animals take quicker steps
  };
  f.face = f.dir;
  dress(f);
  const [top, low] = range(f), foot = y + (zone(f) === "sky" || zone(f) === "tree" ? 0 : f.h / 2);
  f.foot = foot < top || foot > low ? rnd(top, low) : foot;  // tapped where it cannot live: anywhere it can, so they do not pile up
  f.goal = f.foot;
  return f;
}
function trim() {
  const here = herd.filter(f => !f.leaving);
  for (const f of here.slice(0, Math.max(0, here.length - save.limit))) f.leaving = true;
  while (herd.length > save.limit + 8) herd.splice(herd.findIndex(f => f.leaving), 1);
}
async function add(x, y) {
  pop();
  puff(x, y, 9);
  const place = save.place, a = pick(save.found), fresh = !save.found.has(a.id);
  if (fresh) { save.found.add(a.id); store(); }
  let im;
  try { im = await picture(a, lot(a.forms)); } catch (e) { console.error(e); return; }
  if (place !== save.place) return;  // she moved on while the picture loaded
  herd.push(make(a, im, x, y));
  trim();
  if (fresh) {
    chime([523, 659, 784]);
    flyToBook(a, x, y);
  }
}
function react(f) {
  speak(f.a);
  f.dart = 1; f.going = true;
  const tap = f.a.tap, nose = f.x + f.face * f.w * .42;
  if (zone(f) === "ground") puff(f.x, f.foot, 6);
  if (zone(f) === "water") splash(f.x, f.foot, 10);
  if (tap === "leap") f.high = 1;
  if (tap === "shake" || f.a.move === "stay") f.shake = 1;
  if (tap === "curl") f.curl = 2.4;
  if (tap === "stink") for (let i = 0; i < 14; i++) bits.push({ kind: "stink", x: f.x - f.face * f.w * .4, y: f.y, vx: -f.face * rnd(10, 90), vy: rnd(-50, 5), r: rnd(6, 13), life: rnd(1, 2) });
  if (tap === "spray") for (let i = 0; i < 26; i++) bits.push({ kind: "drop", x: nose, y: f.y - f.h * .1, vx: f.face * rnd(20, 160), vy: rnd(-330, -160), r: rnd(3, 6), life: 1.6 });
}
function puff(x, y, n) {
  for (let i = 0; i < n; i++) bits.push({ kind: "dust", x: x + rnd(-14, 14), y, vx: rnd(-60, 60), vy: rnd(-55, -5), r: rnd(3, 8), life: rnd(.5, 1) });
  if (bits.length > 220) bits.splice(0, bits.length - 220);
}
function splash(x, y, n) {
  for (let i = 0; i < n; i++) bits.push({ kind: "drop", x, y, vx: rnd(-90, 90), vy: rnd(-200, -80), r: rnd(2, 5), life: 1 });
  if (bits.length > 220) bits.splice(0, bits.length - 220);
}

const beatOf = { walk: 8, run: 11, hop: 6.5, waddle: 5, slither: 5, swim: 2.4, fly: 7, flutter: 5, wing: 9, glide: 2, stay: 1.6, climb: 3, hang: 1.5, perch: 1.8 };
function move(f, dt) {
  f.age += dt;
  for (const k of ["dart", "shake", "curl"]) f[k] = Math.max(0, f[k] - dt);
  f.high = Math.max(0, f.high - dt * .8);
  const how = f.a.move, where = zone(f), half = f.w / 2;
  // land animals stop and look around now and then; runners and flyers keep going
  if (where === "ground" && how !== "run" && Math.random() < dt / (f.going ? 6 : 2.5)) f.going = !f.going;
  if (where === "ground" && f.going && !f.leaving && Math.random() < dt / 9) f.dir = -f.dir;
  f.pace += clamp((f.going || f.leaving ? 1 : 0) - f.pace, -dt * 3, dt * 3);
  const rolling = f.curl > 0, still = where === "tree" || how === "stay";
  f.phase += dt * beatOf[how] * f.beat * (still || where !== "ground" ? 1 + f.dart * 1.5 : f.pace * (1 + f.dart));
  const hop = Math.abs(Math.sin(f.phase)), [top, low] = range(f);
  if (where === "tree") {
    if (f.leaving) f.foot -= Math.max(200, H / 3) * dt;
    else {
      if (how === "climb" && Math.random() < dt / 4) f.goal = rnd(top, low);
      f.foot = clamp(f.foot + clamp(f.goal - f.foot, -1, 1) * (14 + f.dart * 60) * dt, top, low);
    }
    f.x = clamp(f.x, Math.min(half, W / 2), Math.max(W - half, W / 2));
    f.y = f.foot; f.face = f.dir;
    return;
  }
  if (f.leaving) f.x += f.dir * Math.max(220, W / 3) * dt;
  else {
    f.x += f.dir * f.speed * f.pace * (1 + f.dart * (how === "run" ? 2 : 4)) * (how === "hop" ? hop * 1.5 : 1) * (rolling ? 3 : 1) * dt;
    if (f.x < half * .8) f.dir = 1;
    else if (f.x > W - half * .8) f.dir = -1;
    if (W < half * 1.6) f.x = W / 2;
  }
  f.face += clamp(f.dir - f.face, -dt * 6, dt * 6);
  if (how !== "stay" && Math.random() < dt / 4) f.goal = f.foot + rnd(-.14, .14) * H;
  f.goal = clamp(f.goal, top, low);
  f.foot = clamp(f.foot + clamp(f.goal - f.foot, -1, 1) * (where === "sky" ? 22 : 9) * f.pace * dt, top, low);
  const jump = Math.sin(clamp(1 - f.high, 0, 1) * Math.PI) * H * .16 * (f.high > 0) + (rolling || where !== "ground" ? 0 : Math.sin(f.dart * Math.PI) * 26);
  const lift = jump + f.pace * ({ hop: hop * f.h * .4, run: hop * f.h * .1 }[how] || 0);
  const goal = where === "sky" ? f.foot + Math.sin(f.phase * .5) * (how === "flutter" ? 22 : 8) : f.foot - f.h / 2 - lift + (where === "water" ? Math.sin(f.phase) * 3 : 0);
  if (f.age < 1.2 && f.y < goal - 2) {  // a new animal drops from where she tapped to where it belongs
    f.fall += 1500 * dt; f.y = Math.min(goal, f.y + f.fall * dt);
    if (f.y === goal) where === "water" ? splash(f.x, f.foot, 12) : where === "ground" && puff(f.x, f.foot, 6);
  } else f.y = f.age < 1.2 ? f.y + (goal - f.y) * Math.min(1, dt * 8) : goal;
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
/** Draws the lower part in strips that lift one after another: walking legs. */
function legs(c, s, w, h, n, lift) {
  const hip = .62, sy = s.height * hip, sw = s.width / n;
  for (let i = 0; i < n; i++) c.drawImage(s, i * sw, sy, Math.min(sw + 1, s.width - i * sw), s.height - sy, -w / 2 + i * w / n, h * (hip - .5), w / n + 1 / DPR, h * (1 - hip) * (1 - lift((i + .5) / n)));
  c.drawImage(s, 0, 0, s.width, sy, -w / 2, -h / 2, w, h * hip + 1 / DPR);
}
/** Turn around a point given as parts of the picture, (0, 0) being the middle. */
const tilt = (c, a, x, y) => { c.translate(x, y); c.rotate(a); c.translate(-x, -y); };
const whole = (c, s, w, h) => c.drawImage(s, -w / 2, -h / 2, w, h);
const outer = u => Math.max(0, Math.abs(u - .5) * 2 - .18);  // wing tips of birds seen from the front
const GAIT = {  // t = phase, p = pace: 0 standing, 1 going
  walk: (c, s, w, h, t, n, p) => { c.translate(0, -Math.abs(Math.sin(t)) * h * .015 * p); tilt(c, Math.sin(t) * .018 * p, 0, h / 2); legs(c, s, w, h, n(w), u => .16 * p * Math.max(0, Math.sin(t + u * 11))); },
  run: (c, s, w, h, t) => { c.rotate(-Math.cos(t * 2) * .09); whole(c, s, w, h); },
  hop: (c, s, w, h, t, n, p) => { const k = Math.sin(t * 2) * p; tilt(c, -.13 * k, 0, h / 2); c.scale(1 - .05 * k, 1 + .05 * k); whole(c, s, w, h); },
  waddle: (c, s, w, h, t, n, p) => { tilt(c, Math.sin(t) * .06 * (.25 + p), 0, h / 2); whole(c, s, w, h); },
  slither: (c, s, w, h, t, n) => cols(c, s, w, h, n(w), u => [Math.sin(t * 1.4 + u * 8) * h * .07, 1, 1]),
  stay: (c, s, w, h, t, n) => rows(c, s, w, h, n(h), 1, v => [Math.sin(t - v) * w * .045 * (1 - v) ** 1.5, 1, 1]),
  swim: (c, s, w, h, t) => { c.rotate(Math.sin(t) * .035); whole(c, s, w, h); },
  fly: (c, s, w, h, t, n) => cols(c, s, w, h, n(w) + 6, u => { const q = Math.sin(t); return [-q * h * .42 * outer(u) ** 1.4, 1, 1]; }),
  wing: (c, s, w, h, t, n) => { const q = .5 + .5 * Math.sin(t); rows(c, s, w, h, n(h), 1, v => [0, 1, v < .5 ? 1 - .75 * q : 1]); },
  flutter: (c, s, w, h, t) => { c.rotate(Math.sin(t * .4) * .15); c.scale(.4 + .6 * Math.abs(Math.sin(t)), 1); whole(c, s, w, h); },
  glide: (c, s, w, h, t) => { c.rotate(Math.sin(t) * .1); whole(c, s, w, h); },
  climb: (c, s, w, h, t) => { c.rotate(Math.sin(t) * .03); whole(c, s, w, h); },
  hang: whole, perch: whole,
};
const barkY = f => front(0) + f.w * .1;
/** The tree, vine or swing that an animal holds on to, drawn from the top of the screen. */
function hold(c, f) {
  const strip = (x, y0, y1, w, colour, lit) => { c.fillStyle = colour; c.fillRect(x - w / 2, y0, w, y1 - y0); c.fillStyle = lit; c.fillRect(x - w / 2, y0, w * .3, y1 - y0); };
  if (f.a.move === "climb") {
    const x = (f.a.at - .5) * f.w * f.dir, w = Math.max(16, f.w * .2), end = f.leaving ? H : barkY(f) - f.y;
    strip(x + (f.a.at > .6 ? f.dir * w * .5 : 0), -f.y, end, w, "#8a6444", "#a57d58");
    return;
  }
  const stone = save.place === "cave";  // no vines in the dark
  c.lineCap = "round"; c.strokeStyle = stone ? "#7a6670" : "#5f8a3c"; c.lineWidth = stone ? 9 : 4;
  const y = f.a.move === "perch" ? (f.a.at - .5) * f.h : -f.h * .47, reach = f.w * (f.a.move === "perch" ? .5 : .42) + 8;
  c.beginPath(); for (const k of [-1, 1]) { c.moveTo(k * reach, -f.y - 60); c.lineTo(k * reach, y); } c.stroke();
  c.fillStyle = "#6fae4a";
  if (!stone) for (const k of [-1, 1]) for (let q = y - 18; q > -f.y - 40; q -= 34) { c.beginPath(); c.ellipse(k * reach + (q % 68 ? 7 : -7), q, 8, 4, .5, 0, 7); c.fill(); }
  const thick = clamp(f.w * .09, 6, 12);
  c.strokeStyle = stone ? "#6a5862" : "#6b4a30"; c.lineWidth = thick; c.beginPath(); c.moveTo(-reach - 8, y); c.lineTo(reach + 8, y); c.stroke();
  c.strokeStyle = stone ? "#a08c94" : "#8f6a48"; c.lineWidth = thick * .35; c.beginPath(); c.moveTo(-reach - 6, y - thick * .2); c.lineTo(reach + 6, y - thick * .2); c.stroke();
}
function draw(c, f) {
  const alone = !!f.skins, where = zone(f);  // alone = shown big in the book
  if (!alone && where === "ground") {
    c.fillStyle = "#3a240f"; c.globalAlpha = .2; c.beginPath(); c.ellipse(f.x, f.foot, f.w * .4, f.w * .06 + 2, 0, 0, 7); c.fill(); c.globalAlpha = 1;
  }
  c.save();
  c.translate(f.x, f.y);
  const born = Math.min(1, f.age * 3), bounce = born < 1 ? born * (1.7 - .7 * born) : 1;
  if (!alone && where === "tree") {
    if (f.a.move !== "climb") tilt(c, Math.sin(f.phase) * (f.a.move === "hang" ? .05 : .025) * (1 + f.dart * 3), 0, -f.y - 60);
    hold(c, f);
  }
  const turn = Math.abs(f.face) < .12 ? .12 * f.dir : f.face, ball = Math.min(1, f.curl * 3, (2.4 - f.curl) * 4) * (f.curl > 0);
  c.scale(turn * bounce, bounce);
  if (f.shake) { c.translate(Math.sin(f.age * 60) * 3 * f.shake, 0); c.rotate(Math.sin(f.age * 45) * .05 * f.shake); }
  if (ball) {  // rolled up: the picture shows through a round window
    const r = Math.min(f.w, f.h) * .5;
    c.translate(0, (f.h / 2 - r) * ball); c.rotate(f.age * 7 * ball);
    c.beginPath(); c.ellipse(0, 0, f.w / 2 + (r - f.w / 2) * ball, f.h / 2 + (r - f.h / 2) * ball, 0, 0, 7); c.clip();
    c.scale(1 + .2 * ball, 1 + .2 * ball);
    whole(c, f.skin, f.w, f.h);
  } else GAIT[f.a.move](c, f.skin, f.w, f.h, f.phase, long => alone ? 90 : clamp(Math.round(long / 7), 10, 26), f.pace);
  c.restore();
  if (!alone && where === "water") {
    c.strokeStyle = "#ffffffaa"; c.lineWidth = 2.5; c.lineCap = "round";
    for (const [k, y] of [[.52, -2], [.36, 4]]) { c.beginPath(); c.ellipse(f.x, f.foot + y, f.w * k + Math.sin(f.phase) * 3, f.w * .06, 0, .3, Math.PI - .3); c.stroke(); }
  }
}

// ---- decorations ----
/** Place a decoration on the ground; its spot is saved as fractions, so it survives turning the phone. */
function settle(p) {
  p.x = p.spot[1] * W; p.ground = front(p.spot[2]);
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
}
function plantAt(x, y) {
  const here = save.decor[save.place], spot = [chosen, clamp(x / W, 0, 1), clamp((y - front(0)) / (front(1) - front(0)), 0, 1)];
  here.push(spot);
  while (here.length > PLANTS) uproot(plants.find(p => p.spot === here[0]) || { spot: here[0] });
  store(); pop(); puff(x, y, 5);
  return plant(spot);
}
function uproot(p) {
  const here = save.decor[save.place];
  here.splice(here.indexOf(p.spot), 1);
  if (plants.includes(p)) plants.splice(plants.indexOf(p), 1);
  store();
}
function sway(c, p, dt) {
  p.age += dt; p.phase += dt * (1 + p.poke * 3); p.poke = Math.max(0, p.poke - dt * .6);
  const { w, h, phase: t, skin: s } = p, born = Math.min(1, p.age * 3);
  c.save();
  c.translate(p.x, p.ground);
  c.scale(born, born * (1.5 - .5 * born));
  c.translate(0, -h / 2);
  if (p.a.move === "sway") rows(c, s, w, h, clamp(Math.round(h / 9), 8, 24), 1, v => [Math.sin(t * 1.2 + (1 - v)) * w * .035 * (1 - v) ** 2 * (1 + p.poke * 2), 1, 1]);
  else { tilt(c, Math.sin(t * 14) * .05 * p.poke, 0, h / 2); whole(c, s, w, h); }
  c.restore();
}

const COLOUR = { drop: "#d5f3ff", stink: "#a9c94a" };
function drawBits(dt) {
  for (let i = bits.length; i--;) {
    const b = bits[i];
    b.life -= dt; b.x += b.vx * dt; b.y += b.vy * dt;
    if (b.life <= 0) { bits.splice(i, 1); continue; }
    if (b.kind === "drop") b.vy += 620 * dt; else b.r += 12 * dt;
    ctx.globalAlpha = Math.min(1, b.life) * (b.kind === "drop" ? .95 : .5);
    ctx.fillStyle = COLOUR[b.kind] || PLACES[save.place].speck;
    ctx.beginPath(); ctx.arc(b.x, b.y, b.r, 0, 7); ctx.fill();
  }
  ctx.globalAlpha = 1;
}
function drawLand() {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.drawImage(back, 0, 0);
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  if (PLACES[save.place].water) {
    ctx.strokeStyle = "#fff"; ctx.globalAlpha = .35; ctx.lineWidth = 3; ctx.lineCap = "round";
    for (let i = 0; i < 9; i++) { const x = (i * 131 + time * (6 + i % 3 * 4)) % (W + 80) - 40, y = H * (SHORE + .05 + i * 37 % 100 / 100 * .23); ctx.beginPath(); ctx.moveTo(x - 16, y); ctx.quadraticCurveTo(x, y - 6, x + 16, y); ctx.stroke(); }
    ctx.globalAlpha = 1;
  }
  if (!$("tray").hidden) {  // show where things can be planted
    ctx.strokeStyle = "#fff"; ctx.globalAlpha = .55 + .35 * Math.sin(time * 4); ctx.lineWidth = 4; ctx.setLineDash([2, 12]); ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(0, H * HORIZON + 8); ctx.lineTo(W, H * HORIZON + 8); ctx.stroke();
    ctx.setLineDash([]); ctx.globalAlpha = 1;
  }
}

/** From back to front: what stands lower on the screen is nearer. Trees with animals are behind, flyers in front. */
const depth = f => f.spot ? f.ground : ({ tree: 0, sky: H * 2 })[zone(f)] ?? f.foot;
const byDepth = () => [...plants, ...herd].sort((a, b) => depth(a) - depth(b));

// ---- frame loop ----
let last = 0, bigOne = null;
function frame(now) {
  const dt = Math.min(.05, (now - last) / 1000 || 0);
  last = now; time += dt;
  if ($("book").hidden && $("places").hidden) {
    drawLand();
    for (const f of herd) move(f, dt);
    for (let i = herd.length; i--;) if (herd[i].leaving && (herd[i].x < -herd[i].w || herd[i].x > W + herd[i].w || herd[i].y < -herd[i].h)) herd.splice(i, 1);
    for (const f of byDepth()) f.spot ? sway(ctx, f, dt) : draw(ctx, f);
    drawBits(dt);
  } else if (bigOne) {
    const c = $("big").firstElementChild, g = c.getContext("2d");
    bigOne.phase += dt * beatOf[bigOne.a.move] * bigOne.beat * .7; bigOne.age += dt;
    bigOne.skin = bigOne.skins[Math.floor(bigOne.age / 2.5) % bigOne.skins.length];  // show each real colour in turn
    g.setTransform(DPR, 0, 0, DPR, 0, 0);
    g.clearRect(0, 0, W, H);
    draw(g, bigOne);
  }
  requestAnimationFrame(frame);
}

// ---- taps ----
land.addEventListener("pointerdown", e => {
  if (e.button) return;
  const x = e.clientX, y = e.clientY;
  const near = (cx, cy, w, h) => ((x - cx) / Math.max(w, 26)) ** 2 + ((y - cy) / Math.max(h, 26)) ** 2 < 1;
  const top = byDepth().reverse(), hit = top.find(f => !f.spot && !f.leaving && near(f.x, f.y, f.w * .48, f.h * .5));
  const over = k => top.find(p => p.spot && near(p.x, p.ground - p.h / 2, p.w * k, p.h * k));
  if (!$("tray").hidden && y > H * HORIZON) {  // decorating: plant on the ground, or pull out what is there
    const old = over(.36);
    if (old) { uproot(old); swish(); puff(x, y, 7); } else plantAt(x, y);
  } else if (hit) react(hit);
  else if (over(.4)) { const p = over(.4); p.poke = 1; swish(); puff(p.x, p.ground - p.h * .7, 4); }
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
  herd.length = bits.length = plants.length = 0;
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
const PAGES = { all: null, hunter: "lion", hoof: "giraffe", monkey: "ring-tailed-lemur", small: "european-rabbit", bird: "scarlet-macaw", reptile: "panther-chameleon", bug: "seven-spot-ladybird" };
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
      if (only.length) for (const f of herd) if (!only.includes(f.a.id)) f.leaving = true;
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
$("lang").onclick = () => { save.lang = save.lang === "en" ? "id" : "en"; store(); tell(bigOne.a); pop(); };
async function showBig(a) {
  let skins;
  try { skins = await Promise.all(a.forms.map((_, n) => picture(a, n))); } catch (e) { console.error(e); return; }
  const c = $("big").firstElementChild;
  c.width = W * DPR; c.height = H * DPR;
  const wide = W > H;  // the text is beside the animal, or under it
  bigOne = make(a, skins[0], W * (wide ? .22 : .5), H * (wide ? .5 : .24));
  const k = Math.min(W * (wide ? .38 : .78) / a.w, H * (wide ? .7 : .28) / a.h);
  Object.assign(bigOne, { w: a.w * k, h: a.h * k, dir: 1, face: 1, skin: skins[0], skins });
  tell(a);
  $("big").hidden = false; $("card").scrollTop = 0;
  pop();
}
function closeBig() { $("big").hidden = true; bigOne = null; }
/** Also called by the Android back button. Returns false when there is nothing left to close. */
function goBack() {
  if (bigOne) closeBig();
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

addEventListener("resize", () => { resize(); if (bigOne) showBig(bigOne.a); });
addEventListener("contextmenu", e => e.preventDefault());
document.addEventListener("visibilitychange", () => document.hidden ? ac?.suspend() : ac?.resume());
enter(save.place); labels(); requestAnimationFrame(frame);
