"use strict";
const $ = id => document.getElementById(id);
const LIMITS = [5, 10, 20, 30, 40], RARE = 1 / 15, NEW_BOOST = 5;
const rnd = (a, b) => a + Math.random() * (b - a);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// ---- saved progress ----
function readSave(text) {
  let s;
  try { s = JSON.parse(text); } catch { s = null; }
  return {
    found: new Set(Array.isArray(s?.found) ? s.found.filter(id => ANIMALS.some(a => a.id === id)) : []),
    limit: LIMITS.includes(s?.limit) ? s.limit : 20,
    sound: s?.sound !== false,
  };
}
let stored = null;
try { stored = localStorage.getItem("tapfish"); } catch { /* storage blocked: play without saving */ }
const save = readSave(stored);
function store() {
  try { localStorage.setItem("tapfish", JSON.stringify({ found: [...save.found], limit: save.limit, sound: save.sound })); } catch { /* same */ }
}

// ---- which animal comes next ----
/** Index of a random entry; bigger weights come up more often. */
function lot(weights) {
  let r = Math.random() * weights.reduce((sum, w) => sum + w, 0);
  return Math.max(0, weights.findIndex(w => (r -= w) < 0));
}
function pick(found) {
  const rare = Math.random() < RARE;
  const pool = ANIMALS.filter(a => !!a.extinct === rare);
  return pool[lot(pool.map(a => found.has(a.id) ? 1 : NEW_BOOST))];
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

// ---- sea ----
const sea = $("sea"), ctx = sea.getContext("2d"), back = document.createElement("canvas");
let W, H, DPR, time = 0, weeds = [];
const sandY = x => H * .84 + Math.sin(x / W * 5 + 1) * H * .015;
function resize() {
  const oldW = W, oldH = H;
  W = innerWidth; H = innerHeight; DPR = Math.min(devicePixelRatio || 1, 2);
  sea.width = back.width = W * DPR; sea.height = back.height = H * DPR;
  const b = back.getContext("2d");
  b.scale(DPR, DPR);
  const water = b.createLinearGradient(0, 0, 0, H);
  water.addColorStop(0, "#7fe0ee"); water.addColorStop(.45, "#2fb1d8"); water.addColorStop(1, "#1a78b4");
  b.fillStyle = water; b.fillRect(0, 0, W, H);
  const hill = (y, colour, k, p) => {
    b.fillStyle = colour; b.beginPath(); b.moveTo(0, H);
    for (let x = 0; x <= W + 20; x += 20) b.lineTo(x, H * y + Math.sin(x / W * k + p) * H * .045);
    b.lineTo(W, H); b.fill();
  };
  hill(.74, "#2a94c4", 7, 0); hill(.8, "#2384b3", 5, 2);
  b.fillStyle = "#f3d99a"; b.beginPath(); b.moveTo(0, H);
  for (let x = 0; x <= W + 20; x += 20) b.lineTo(x, sandY(x));
  b.lineTo(W, H); b.fill();
  b.fillStyle = "#e4c27c";
  for (let i = 0; i < W / 14; i++) {
    const x = i * 97 % W, y = H * (.88 + i * 53 % 100 / 100 * .11);
    b.beginPath(); b.ellipse(x, y, 7, 2.5, 0, 0, 7); b.fill();
  }
  for (const [x, r, c] of [[.12, .05, "#8a9bb0"], [.17, .03, "#a5b3c4"], [.86, .045, "#8a9bb0"]]) {
    const s = r * Math.min(W, H) * 1.4;
    b.fillStyle = c; b.beginPath(); b.ellipse(W * x, sandY(W * x) + 4, s * 1.4, s, 0, Math.PI, 0); b.fill();
  }
  weeds = [.05, .08, .22, .7, .78, .94].map((x, i) => ({ x: W * x, h: H * (.16 + i * 37 % 10 / 70), c: i % 2 ? "#2f9e6b" : "#46b96f" }));
  for (const f of oldW ? fish : []) { f.x *= W / oldW; f.y *= H / oldH; dress(f); }
}

// ---- animals ----
const fish = [], bits = [], pictures = {};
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
/** Size the animal for this screen and paint its own copy. */
function dress(f) {
  const k = clamp(Math.min(W, H) * .25, 80, 210) * f.a.size * f.grow / Math.max(f.a.w, f.a.h);
  f.w = f.a.w * k; f.h = f.a.h * k;
  f.skin = document.createElement("canvas");
  f.skin.width = Math.ceil(f.w * DPR); f.skin.height = Math.ceil(f.h * DPR);
  const c = f.skin.getContext("2d");
  c.drawImage(f.im, 0, 0, f.skin.width, f.skin.height);
}
function make(a, im, x, y) {
  const f = {
    a, im, x, y, grow: rnd(.82, 1.18), age: 0, phase: rnd(0, 7), dart: 0, puff: 0,
    dir: Math.random() < .5 ? -1 : 1, vy: 0, goalY: y, leaving: false,
    speed: a.move === "swim" ? rnd(38, 75) : a.move === "drift" ? rnd(10, 22) : rnd(8, 20),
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
  const a = pick(save.found), fresh = !save.found.has(a.id);
  if (fresh) { save.found.add(a.id); store(); }
  let im;
  try { im = await picture(a, lot(a.forms)); } catch (e) { console.error(e); return; }
  fish.push(make(a, im, x, y));
  trim();
  if (a.extinct) for (let i = 0; i < 16; i++) bits.push({ kind: "star", x, y, vx: rnd(-130, 130), vy: rnd(-130, 130), r: rnd(5, 11), life: 1.3 });
  if (fresh) {
    chime(a.extinct ? [523, 659, 784, 1047, 1319] : [523, 659, 784]);
    flyToBook(a, x, y);
  }
}
function react(f) {
  swish();
  f.dart = 1;
  splash(f.x, f.y, 5);
  if (f.a.from === "tetraodontiformes") f.puff = 2.2;
  else if (f.a.from === "octopodiformes" || f.a.from === "decapodiformes")
    for (let i = 0; i < 12; i++) bits.push({ kind: "ink", x: f.x, y: f.y, vx: rnd(-45, 45), vy: rnd(-35, 45), r: rnd(14, 30), life: 1.8 });
  if (f.a.move !== "crawl") f.goalY = rnd(.15, .75) * H;
}
function splash(x, y, n) {
  for (let i = 0; i < n; i++) bits.push({ kind: "bubble", x, y, vx: rnd(-50, 50), vy: rnd(-120, -30), r: rnd(3, 9), life: rnd(.8, 1.8) });
  if (bits.length > 220) bits.splice(0, bits.length - 220);
}

function move(f, dt) {
  f.age += dt; f.dart = Math.max(0, f.dart - dt); f.puff = Math.max(0, f.puff - dt);
  f.phase += dt * (1 + f.dart * 2);
  const half = f.w / 2, crawl = f.a.move === "crawl";
  if (f.leaving) f.x += f.dir * Math.max(220, W / 3) * dt;
  else {
    f.x += f.dir * f.speed * (1 + f.dart * (crawl ? 6 : 5)) * dt;
    if (f.x < half * .7) f.dir = 1;
    if (f.x > W - half * .7) f.dir = -1;
    if (W < half * 1.4) f.x = W / 2;
  }
  f.face += clamp(f.dir - f.face, -dt * 5, dt * 5);
  if (crawl) {
    const floor = sandY(f.x) + H * .07 - f.h / 2 + f.grow * H * .02;
    f.y = f.y < floor - 3 ? Math.min(floor, f.y + (120 + H * .2) * dt) : floor - Math.sin(Math.min(1, f.dart) * Math.PI) * 45;
  } else {
    if (!f.leaving && Math.random() < dt / 5) f.goalY = f.y + rnd(-.2, .2) * H;
    f.goalY = clamp(f.goalY, Math.min(f.h / 2 + 10, H * .4), Math.max(H * .8 - f.h / 2, H * .4));
    f.vy += (clamp((f.goalY - f.y) * .8, -60, 60) * (1 + f.dart) - f.vy) * Math.min(1, dt * 2);
    f.y += f.vy * dt;
  }
}
/** Bend the still picture: a wave runs to the tail (swim) or down to the tentacles (drift); crawlers rock. */
function draw(c, f) {
  const s = f.skin, { w, h } = f, t = f.phase;
  c.save();
  c.translate(f.x, f.y);
  const born = Math.min(1, f.age * 3), bounce = born < 1 ? born * (1.7 - .7 * born) : 1;
  const calm = f.a.from === "tetraodontiformes" ? .75 + .55 * Math.sin(Math.min(1, f.puff / .5, (2.2 - f.puff) / .25) * Math.PI / 2) * (f.puff > 0) : 1;
  const turn = Math.abs(f.face) < .12 ? .12 * (f.dir) : f.face;
  c.scale(turn * bounce * calm, bounce * calm);
  if (f.a.move === "crawl") {
    c.rotate(Math.sin(t * 7) * .035);
    c.drawImage(s, -w / 2, -h / 2 + Math.abs(Math.sin(t * 7)) * -h * .02, w, h);
  } else if (f.a.move === "swim") {
    c.rotate(clamp(f.vy / 160, -.35, .35));
    const n = f.skins ? 90 : clamp(Math.round(w / 7), 10, 26), sw = s.width / n, dw = w / n;
    for (let i = 0; i < n; i++) {
      const tail = 1 - (i + .5) / n, dy = Math.sin(t * 6 + tail * 4) * h * .09 * tail * tail;
      c.drawImage(s, i * sw, 0, Math.min(sw + 1, s.width - i * sw), s.height, -w / 2 + i * dw, -h / 2 + dy, dw + 1 / DPR, h);
    }
  } else {
    const beat = Math.sin(t * 2.6) * .045;
    c.scale(1 + beat, 1 - beat);
    const n = f.skins ? 90 : clamp(Math.round(h / 7), 10, 26), sh = s.height / n, dh = h / n;
    for (let i = 0; i < n; i++) {
      const low = (i + .5) / n, dx = Math.sin(t * 2.6 - low * 5) * w * .05 * low * low;
      c.drawImage(s, 0, i * sh, s.width, Math.min(sh + 1, s.height - i * sh), -w / 2 + dx, -h / 2 + i * dh, w, dh + 1 / DPR);
    }
  }
  c.restore();
}

function drawBits(dt) {
  for (let i = bits.length; i--;) {
    const b = bits[i];
    b.life -= dt; b.x += b.vx * dt; b.y += b.vy * dt;
    if (b.life <= 0 || b.y < -20) { bits.splice(i, 1); continue; }
    ctx.globalAlpha = Math.min(1, b.life) * (b.kind === "ink" ? .55 : .9);
    ctx.beginPath();
    if (b.kind === "bubble") {
      b.vx *= 1 - dt * 2; b.vy -= 30 * dt;
      ctx.arc(b.x, b.y, b.r, 0, 7); ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.stroke();
    } else if (b.kind === "ink") {
      b.r += 14 * dt;
      ctx.arc(b.x, b.y, b.r, 0, 7); ctx.fillStyle = "#2b2146"; ctx.fill();
    } else {
      for (let k = 0; k < 8; k++) { const r = k % 2 ? b.r * .35 : b.r, q = k * Math.PI / 4; ctx.lineTo(b.x + Math.cos(q) * r, b.y + Math.sin(q) * r); }
      ctx.fillStyle = "#fff3a0"; ctx.fill();
    }
  }
  ctx.globalAlpha = 1;
}
function drawSea() {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.drawImage(back, 0, 0);
  ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  ctx.fillStyle = "#ffffff14";
  for (let i = 0; i < 4; i++) {
    const x = W * (.1 + i * .26) + Math.sin(time * .3 + i * 2) * W * .05, w = W * (.05 + i % 2 * .04);
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x + w, 0); ctx.lineTo(x + w * 2 - W * .12, H * .8); ctx.lineTo(x - w - W * .12, H * .8); ctx.fill();
  }
  ctx.lineCap = "round"; ctx.lineWidth = clamp(W * .012, 7, 14);
  for (const p of weeds) {
    const y = sandY(p.x) + 8, k = Math.sin(time + p.x) * 14;
    ctx.strokeStyle = p.c; ctx.beginPath(); ctx.moveTo(p.x, y);
    ctx.bezierCurveTo(p.x - 16, y - p.h * .35, p.x + 18 + k * .5, y - p.h * .65, p.x + k, y - p.h); ctx.stroke();
  }
}

// ---- frame loop ----
let last = 0, bigFish = null;
function frame(now) {
  const dt = Math.min(.05, (now - last) / 1000 || 0);
  last = now; time += dt;
  if ($("book").hidden) {
    drawSea();
    for (const f of fish) move(f, dt);
    for (let i = fish.length; i--;) if (fish[i].leaving && (fish[i].x < -fish[i].w || fish[i].x > W + fish[i].w)) fish.splice(i, 1);
    if (Math.random() < dt * .7) bits.push({ kind: "bubble", x: rnd(0, W), y: H * .86, vx: 0, vy: -50, r: rnd(3, 7), life: 6 });
    for (const f of fish) draw(ctx, f);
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
  const hit = [...fish].reverse().find(f => !f.leaving && ((x - f.x) / Math.max(f.w * .45, 26)) ** 2 + ((y - f.y) / Math.max(f.h * .45, 26)) ** 2 < 1);
  if (hit) react(hit); else add(x, y);
});
$("limit").onclick = () => {
  save.limit = LIMITS[(LIMITS.indexOf(save.limit) + 1) % LIMITS.length];
  store(); trim(); labels(); pop();
};
$("sound").onclick = () => { save.sound = !save.sound; store(); labels(); pop(); };

// ---- sticker book ----
function labels() {
  $("limit").lastElementChild.textContent = save.limit;
  $("bookBtn").lastElementChild.textContent = save.found.size;
  $("sound").setAttribute("aria-pressed", save.sound);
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
function openBook() {
  $("grid").replaceChildren(...ANIMALS.map(a => {
    const b = document.createElement("button"), im = new Image(), known = save.found.has(a.id);
    im.src = file(a); im.alt = ""; im.loading = "lazy";
    b.classList.toggle("unknown", !known); b.classList.toggle("rare", !!a.extinct);
    b.setAttribute("aria-label", known ? a.name : "Not found yet");
    b.disabled = !known;
    b.append(im);
    b.onclick = () => showBig(a);
    return b;
  }));
  $("book").hidden = false; $("book").scrollTop = 0;
}
async function showBig(a) {
  let skins;
  try { skins = await Promise.all(a.forms.map((_, n) => picture(a, n))); } catch (e) { console.error(e); return; }
  const c = $("big").firstElementChild;
  c.width = W * DPR; c.height = H * DPR;
  bigFish = make(a, skins[0], W / 2, H * .43);
  const k = Math.min(W * .8 / a.w, H * .6 / a.h);
  Object.assign(bigFish, { w: a.w * k, h: a.h * k, dir: 1, face: 1, skin: skins[0], skins });
  $("big").lastElementChild.textContent = a.name;
  $("big").hidden = false;
  pop();
}
function closeBig() { $("big").hidden = true; bigFish = null; }
/** Also called by the Android back button. Returns false when there is nothing left to close. */
function goBack() {
  if (bigFish) closeBig();
  else if (!$("book").hidden) $("book").hidden = true;
  else return false;
  return true;
}
$("bookBtn").onclick = openBook;
$("close").onclick = () => { closeBig(); $("book").hidden = true; };
$("big").onclick = closeBig;
addEventListener("keydown", e => { if (e.key === "Escape") goBack(); });

addEventListener("resize", () => { resize(); if (bigFish) showBig(bigFish.a); });
addEventListener("contextmenu", e => e.preventDefault());
document.addEventListener("visibilitychange", () => document.hidden ? ac?.suspend() : ac?.resume());
resize(); labels(); requestAnimationFrame(frame);
