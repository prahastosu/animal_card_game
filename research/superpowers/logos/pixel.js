// Pixel scenes, one per ability, on a 64x64 grid. PIXELS[power][ability](t) draws the moment t (0..1).
// shortcut: only Fire is drawn; powers missing here show their ability list without a picture.
let pen;
const px = (x, y, c, w = 1, h = 1) => { pen.fillStyle = c; pen.fillRect(Math.round(x), Math.round(y), w, h); };
const noise = n => { const v = Math.sin(n * 91.7) * 43758.5; return v - Math.floor(v); };
const clamp = v => Math.max(0, Math.min(1, v));
const HOT = '#fff3b0', GOLD = '#ffb627', ORANGE = '#f4611e', RED = '#b3261e', SKIN = '#f6f1e7', FOE = '#7d8bb5', SMOKE = '#6b6670', STONE = '#4a4550';
const BODY = ['..###..', '..###..', '...#...', '.#####.', '#.###.#', '#.###.#', '..###..', '..#.#..', '..#.#..', '.##.##.'];

function person(x, c = SKIN, y = 43, wave = 0) {
  BODY.forEach((row, j) => [...row].forEach((ch, i) => ch === '#' && px(x + i + Math.round(Math.sin(j + wave) * (wave ? 1.4 : 0)), y + j, c)));
}
function ground() { px(0, 53, STONE, 64, 1); px(0, 54, '#2c2833', 64, 10); }
function ball(x, y, r, t) {
  for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) {
    const d = Math.hypot(i, j) + noise(i * 7 + j * 13 + Math.floor(t * 30)) - .5;
    if (d <= r) px(x + i, y + j, d < r * .35 ? HOT : d < r * .65 ? GOLD : d < r * .85 ? ORANGE : RED);
  }
}
// a tongue of flame standing on (x, base), h pixels tall
function flame(x, base, h, t, seed = 0) {
  for (let j = 0; j < h; j++) {
    const wide = Math.max(1, Math.round((1 - j / h) * 3)), sway = Math.round((noise(seed + j + Math.floor(t * 24)) - .5) * 2 * (j / h) * 2);
    px(x - wide / 2 + sway, base - j, j > h * .7 ? RED : j > h * .4 ? ORANGE : GOLD, wide, 1);
    if (j < h * .25) px(x + sway, base - j, HOT);
  }
}
function sparks(x, y, spread, n, t, c = GOLD) {
  for (let i = 0; i < n; i++) {
    const u = noise(i) * 6.283, r = spread * (.4 + noise(i + 9) * .6);
    px(x + Math.cos(u) * r, y + Math.sin(u) * r + t * t * 6, i % 3 ? c : HOT);
  }
}

const PIXELS = { Fire: {
  'Fireball'(t) {
    ground(); person(6);
    if (t < .25) { person(6); ball(15, 47, 1 + Math.floor(t * 12), t); person(50, FOE); return; }
    if (t < .65) {
      const x = 16 + (t - .25) / .4 * 36;
      for (let i = 1; i < 9; i++) px(x - i * 2, 47 + Math.round((noise(i + Math.floor(t * 30)) - .5) * 4), i < 4 ? ORANGE : RED, 2, 1);
      person(50, FOE); ball(x, 47, 3, t); return;
    }
    const k = (t - .65) / .35;
    person(50 + k * 6, FOE); ball(53, 47, Math.round(8 * (1 - k)) + 1, t); sparks(53, 47, 6 + k * 14, 18, k);
  },
  'Flame whip'(t) {
    ground(); person(8);
    const reach = clamp(t * 1.8), hit = t > .55;
    person(46 + (hit ? clamp((t - .55) * 3) * 6 : 0), FOE, 43 - (hit ? Math.round(Math.sin(clamp((t - .55) * 2.2) * 3.14) * 8) : 0));
    for (let i = 0; i < reach * 70; i++) {
      const s = i / 70, x = 14 + s * 36, y = 47 + Math.sin(s * 9 - t * 16) * 11 * (1 - reach * .55) * Math.sin(s * 3.14);
      px(x, y, s > .85 ? HOT : s > .5 ? GOLD : ORANGE, 2, 2); if (i % 7 === 0) px(x, y - 2, RED);
    }
    if (hit && t < .8) sparks(50, 47, (t - .55) * 40, 14, t);
  },
  'Ring of fire'(t) {
    ground(); const grow = clamp(t * 1.7);
    const at = i => [32 + Math.cos(i / 18 * 6.283 + 1.57) * 22, 49 + Math.sin(i / 18 * 6.283 + 1.57) * 5];
    const draw = front => { for (let i = 0; i < 18; i++) { const [x, y] = at(i); if (i < grow * 18 && (y > 49) === front) flame(x, y + 2, 6 + Math.round(noise(i) * 5 + clamp(t - .5) * 12), t, i); } };
    draw(false); person(29); draw(true);
    person(2 + (t > .7 ? -(t - .7) * 8 : clamp(t * 1.4) * 2), FOE); person(55 - (t > .7 ? -(t - .7) * 8 : clamp(t * 1.4) * 2), FOE);
  },
  'Heat haze decoy'(t) {
    ground();
    const slide = clamp(t * 1.6) * 20, swing = t > .6;
    person(8 + 0, t > .25 ? '#8f8a86' : SKIN);
    person(8 + slide, t < .75 ? SKIN : SMOKE, 43, t > .1 ? t * 30 : 0);
    person(swing ? 54 - clamp((t - .6) * 4) * 18 : 54, FOE);
    for (let i = 0; i < 26; i++) { const y = 52 - ((t * 40 + noise(i) * 30) % 26); px(6 + noise(i + 3) * 40 + Math.sin(y + t * 20), y, i % 2 ? '#c9774a' : '#8a4b34', 1, 2); }
    if (swing && t < .8) { px(30, 46, SKIN, 8, 1); px(31, 48, SKIN, 6, 1); }
  },
  'Ember tracking mark'(t) {
    ground(); person(4);
    const walk = clamp((t - .4) * 1.7), foe = 30 + walk * 24;
    person(foe, FOE);
    px(38, 26, STONE, 7, 27); for (let y = 29; y < 52; y += 5) px(38, y, '#2c2833', 7, 1);
    if (t < .4) { const k = t / .4; ball(11 + k * 22, 46 - Math.sin(k * 3.14) * 14, 1, t); return; }
    const x = foe + 3, y = 46; ball(x, y, 1, t);                        // the ember glows through the wall
    const r = 2 + (t * 6 % 1) * 8; for (let i = 0; i < 20; i++) px(x + Math.cos(i / 3.18) * r, y + Math.sin(i / 3.18) * r, ORANGE);
    px(11, 38, GOLD); px(13, 35, GOLD); px(16, 33, GOLD);
  },
  'Backdraft burst'(t) {
    ground(); px(2, 22, STONE, 30, 31); px(4, 24, '#1d1a22', 26, 29);
    const open = t > .5;
    for (let i = 0; i < 46; i++) if (i < t * 110 && !open) ball(8 + noise(i) * 18, 50 - noise(i + 5) * 22, 2 - (i % 2), 0), px(8 + noise(i) * 18, 50 - noise(i + 5) * 22, SMOKE, 3, 3);
    px(open ? 33 : 28, 34, '#8a5a2b', open ? 2 : 4, 19);
    person(48 + (open ? clamp((t - .5) * 3) * 10 : 0), FOE);
    if (!open) { if (Math.floor(t * 16) % 2) px(14, 48, RED, 3, 2); return; }
    const k = clamp((t - .5) * 2.4);
    for (let i = 0; i < 9; i++) ball(30 + k * i * 3.4, 43 + Math.sin(i * 2.3) * i * .7, Math.round(2 + k * i * .8), t);
    for (let i = 0; i < 5; i++) flame(8 + i * 5, 52, 8 + Math.round(noise(i) * 12), t, i);
  },
  'Flame-jet punch'(t) {
    ground();
    const go = clamp((t - .25) / .3), x = 6 + go * go * 34, hit = t > .55, k = clamp((t - .55) / .45);
    if (t > .1 && !hit) for (let i = 0; i < 4 + go * 10; i++) ball(x - 2 - i * 2.4, 47 + Math.round((noise(i + Math.floor(t * 30)) - .5) * 4), Math.max(1, 3 - Math.floor(i / 3)), t);
    person(x); px(x + 6, 47, SKIN, 4, 1); ball(x + 10, 47, 1, t);
    person(48 + k * 16, FOE, 43 - Math.round(Math.sin(k * 2.4) * 18));
    if (hit && t < .8) { ball(50, 47, Math.round(6 - (t - .55) * 20), t); sparks(50, 47, (t - .55) * 60, 16, 0); }
  },
  'Snuff out any blaze'(t) {
    ground(); person(4);
    px(32, 51, '#8a5a2b', 22, 2); px(36, 49, '#6e451f', 14, 2);
    const left = 1 - clamp((t - .3) / .45);
    if (t > .2) { px(11, 44, SKIN, 3, 1); px(14, 42, SKIN, 1, 3); }
    for (let i = 0; i < 7; i++) if (left > 0) flame(35 + i * 2.7, 49, Math.max(1, Math.round((10 + noise(i) * 16) * left)), t, i);
    if (t > .5) for (let i = 0; i < 14; i++) { const k = (t - .5) * 2, y = 48 - k * 24 * noise(i + 2) - 4; px(34 + noise(i) * 18 + Math.sin(y / 3) * 2, y, k > .7 ? '#3f3b47' : SMOKE, 2, 2); }
  }
} };

function drawPixel(canvas, power, ability, t) {
  pen = canvas.getContext('2d');
  px(0, 0, '#17151a', 64, 64);
  PIXELS[power][ability](t);
}
