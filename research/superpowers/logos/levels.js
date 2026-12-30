// Three levels per power, drawn like the cards: fine lines, one colour, on a -110..110 square.
// Each scene: t from 0 to 1 = ready (to .25), action (to .65), result held.
// shortcut: only some powers have levels; the rest list their abilities without pictures.
let g, ink;
const clamp = v => Math.max(0, Math.min(1, v));
const ease = v => { v = clamp(v); return v * v * (3 - 2 * v); };

// fill and stroke the current path the way the cards do: pale wash, fine line
function paint(fill = .15, width = 1.6, alpha = 1) {
  g.globalAlpha = alpha * fill; g.fillStyle = ink; if (fill) g.fill();
  g.globalAlpha = alpha; g.strokeStyle = ink; g.lineWidth = width; if (width) g.stroke();
  g.globalAlpha = 1;
}
function line(points, width = 1.6, alpha = 1) {
  g.beginPath(); points.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](x, y)); paint(0, width, alpha);
}
function oval(x, y, rx, ry = rx, fill = 0, width = 1.6, alpha = 1, from = 0, to = 6.2832) {
  g.beginPath(); g.ellipse(x, y, Math.max(.1, rx), Math.max(.1, ry), 0, from, to); paint(fill, width, alpha);
}
// the same head and shoulders the cards use; lean tips it away from a blow
function person(x, y, r, fill = .2, alpha = 1, lean = 0) {
  g.save(); g.translate(x, y + r); g.rotate(lean); g.translate(-x, -y - r);
  g.beginPath();
  g.arc(x, y - .62 * r, .38 * r, 124 * Math.PI / 180, 416 * Math.PI / 180);
  for (const [px, py] of [[.24, -.3], [.56, -.2], [.76, 0], [.8, .3], [.8, 1], [-.8, 1], [-.8, .3], [-.76, 0], [-.56, -.2], [-.24, -.3]]) g.lineTo(x + px * r, y + py * r);
  g.closePath(); paint(fill, 1.6, alpha); g.restore();
}
// a flame standing on (x, y): h tall, the tip swaying
function flame(x, y, h, t, fill = .8, alpha = 1, seed = 0) {
  const w = h * .3, s = Math.sin(t * 38 + seed * 2.3) * h * .12;
  g.beginPath(); g.moveTo(x + s, y - h);
  g.bezierCurveTo(x + w * .2 + s, y - h * .7, x + w, y - h * .5, x + w, y - h * .25);
  g.bezierCurveTo(x + w, y + h * .08, x - w, y + h * .08, x - w, y - h * .25);
  g.bezierCurveTo(x - w, y - h * .55, x - w * .1, y - h * .6, x + s, y - h);
  paint(fill, h > 6 ? 1.2 : 0, alpha);
}
const floor = () => line([[-96, 70], [96, 70]], 1.6, .7);
function poly(points, fill = .15, width = 1.6, alpha = 1) {
  g.beginPath(); points.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](x, y)); g.closePath(); paint(fill, width, alpha);
}
// the one using the power; spent (0..1) slumps them to show the cost
const caster = (x, spent = 0) => person(x, 40, 28, .25, 1 - spent * .4, -spent * .4);
const arm = (x1, y1, x2, y2) => line([[x1, y1], [x2, y2]], 3.6);
function flake(x, y, r, alpha = .85) {
  if (r > .5) for (let i = 0; i < 3; i++) { const u = i * 1.047, c = Math.cos(u) * r, s = Math.sin(u) * r; line([[x - c, y - s], [x + c, y + s]], 1.2, alpha); }
}
function spikes(x, y, h, n, gap) {
  if (h > .5) for (let i = 0; i < n; i++) { const cx = x + (i - (n - 1) / 2) * gap; poly([[cx - gap * .55, y], [cx, y - h * (i % 2 ? 1 : .65)], [cx + gap * .55, y]], .35, 1.4); }
}
const rnd = n => { const v = Math.sin((n + 1) * 91.7) * 43758.5; return v - Math.floor(v); };   // same scatter every replay
const drop = (x, y, r) => r > .5 && flame(x, y, r * 2.4, 0, .6);
const rock = (x, y, r, i) => r > .5 && poly([0, 1, 2, 3, 4].map(n => [x + Math.cos(n * 1.257 + i) * r, y + Math.sin(n * 1.257 + i) * r]), .5, 1.2);

const LEVELS = { Fire: [
  { name: 'Fireball', text: 'One thing: throw a ball of flame at a single target.',
    draw(t) {
      const fly = ease((t - .25) / .35), hit = clamp((t - .6) / .2);
      floor();
      person(-66, 40, 30); line([[-52, 44], [-34, 34]], 4);
      person(64, 40, 30, .1, 1, hit * .22);
      if (t < .6) {
        const x = -30 + fly * 88, y = 34 - Math.sin(fly * Math.PI) * 26, size = 8 + ease(t / .25) * 20;
        for (let i = 3; i > 0; i--) if (fly > 0) flame(x - i * 15 * Math.min(1, fly * 2), y + 8 + i * i, size * (1 - i * .2), t, .5, .7 - i * .15, i);
        flame(x, y + 10, size, t); oval(x, y + 3, size * .16, size * .16, 1, 0);
        return;
      }
      for (let i = 0; i < 3; i++) oval(62, 40, 12 + hit * (18 + i * 16), undefined, 0, 1.4, (1 - i * .25) * (1 - hit * .5));
      for (let i = 0; i < 5; i++) flame(48 + i * 9, 70 - (i % 2) * 12, 16 + (i % 3) * 9, t, .7, 1, i);
      for (let i = 0; i < 8; i++) { const u = i * .785; line([[62 + Math.cos(u) * (20 + hit * 14), 40 + Math.sin(u) * (20 + hit * 14)], [62 + Math.cos(u) * (28 + hit * 20), 40 + Math.sin(u) * (28 + hit * 20)]], 1.4, 1 - hit * .6); }
    } },
  { name: 'Ring of fire', text: 'One area: raise a circle of flame that keeps everyone outside it.',
    draw(t) {
      const grow = ease((t - .15) / .45), back = ease((t - .6) / .2);
      const come = ease(t / .45) * 14;
      floor();
      const ring = front => { for (let i = 0; i < 20; i++) {
        const u = Math.PI / 2 + i / 20 * 6.2832, x = Math.cos(u) * 48, y = 68 + Math.sin(u) * 14;
        if (i < grow * 20 && (y > 68) === front) flame(x, y, (front ? 8 : 16) + grow * (front ? 7 : 14) + (i % 3) * 4, t, front ? .45 : .18, front ? 1 : .7, i);
      } };
      oval(0, 68, 48, 14, .06, 1.8, 1, Math.PI / 2, Math.PI / 2 + Math.max(.02, ease(t / .3)) * 6.2832);
      ring(false); person(0, 40, 30); ring(true);
      for (const side of [-1, 1]) person(side * (90 - come + back * 12), 46, 24, .1, 1, side * back * .3);
    } },
  { name: 'Firestorm', text: 'A whole scene: whirl the flames into a towering storm that marches across everything ahead.',
    cost: 'You are left drained and cannot make fire until you rest.',
    draw(t) {
      const grow = ease((t - .15) / .35), march = ease((t - .42) / .26), drained = ease((t - .78) / .18);
      floor();
      person(-72, 40, 28, .25, 1 - drained * .4, -drained * .4);
      for (const side of [-1, 1]) line([[-72 + side * 14, 40], [-72 + side * (30 - drained * 8), 14 + drained * 46]], 3.6, 1 - drained * .4);
      const eye = -26 + march * 82;                                     // the storm's centre
      [4, 38, 72].forEach((x, i) => { const struck = clamp((eye + 30 - x) / 22); person(x, 50, 20, .1, 1 - struck * .35, struck * .5); });
      for (let i = 0; i < 6; i++) { const u = i * 1.9 + t * 9; flame(-72 + Math.cos(u) * 28, 34 + Math.sin(u) * 20 - t * 20, 7 * (1 - grow), t, .6, 1, i); }
      if (grow > 0) {                                                  // the solid body of the funnel
        const sway = j => Math.sin(t * 14 + j * .7) * j * 1.2, edge = (side, j) => [eye + sway(j) + side * (10 + j * 3.6) * grow, 66 - j * 13 * grow];
        g.beginPath(); [0, 1, 2, 3, 4, 5, 6, 7, 8].forEach(j => g.lineTo(...edge(-1, j))); [8, 7, 6, 5, 4, 3, 2, 1, 0].forEach(j => g.lineTo(...edge(1, j))); g.closePath(); paint(.22, 1.8);
      }
      for (let j = 0; j < 9 && grow > 0; j++) {                        // rings of flame, wider the higher they are
        const y = 66 - j * 13 * grow, wide = (10 + j * 3.6) * grow, sway = Math.sin(t * 14 + j * .7) * j * 1.2;
        oval(eye + sway, y, wide, wide * .2, 0, 1.2, .6, 0, Math.PI);
        for (let n = 0; n < 3; n++) {
          const u = t * 22 + j * 1.3 + n * 2.094;
          flame(eye + sway + Math.cos(u) * wide, y + Math.sin(u) * wide * .2, (17 + j * 2.4) * grow, t, Math.sin(u) > 0 ? .75 : .3, 1, j + n);
        }
      }
      for (let i = 0; i < 9; i++) { const x = -34 + i * 15; if (x < eye - 8) flame(x, 70, 12 + (i % 3) * 8, t, .45, 1, i); }   // what it leaves burning
    } }
],
Cold: [
  { name: 'Numbing touch', text: 'One thing: a touch that drains the feeling from one opponent.',
    draw(t) {
      const reach = ease((t - .2) / .3), numb = ease((t - .5) / .25);
      floor(); caster(-60 + reach * 36); arm(-48 + reach * 36, 40, -30 + reach * 56, 40);
      person(34, 40, 30, .1 + numb * .25, 1, numb * .12);
      for (let i = 0; i < 6; i++) flake(34 + Math.cos(i * 1.047) * 30, 40 + Math.sin(i * 1.047) * 30, 10 * clamp(numb * 2 - i * .15), 1);
      for (let i = 0; i < 3; i++) oval(28, 40, numb * (8 + i * 12), undefined, 0, 1.2, (1 - numb) * .9);
    } },
  { name: 'Flash-chill the room', text: 'One area: everything inside the room freezes where it stands.',
    draw(t) {
      const cold = ease((t - .25) / .4);
      poly([[-44, -30], [96, -30], [96, 70], [-44, 70]], .04 + cold * .08, 2);
      floor(); caster(-74); arm(-62, 36, -46, 26);
      [-14, 26, 66].forEach((x, i) => { person(x, 48, 20, .1 + cold * .3); spikes(x, 70, 20 * ease((cold - .3 - i * .15) * 2.5), 3, 12); });
      for (let i = 0; i < 16; i++) { const x = -38 + (i * 37) % 128; flake(x, -24 + ((rnd(i) * 60 + t * 60) % 60), x < -44 + cold * 150 ? 5 : 0); }
      if (t > .25 && t < .7) line([[-44 + cold * 140, -30], [-44 + cold * 140, 70]], 2.4, .8);
    } },
  { name: 'Endless winter', text: 'A whole scene: snow buries the land and ice closes over everything in it.',
    cost: 'The cold takes you too: your hands stay numb and slow afterwards.',
    draw(t) {
      const snow = ease((t - .15) / .6), spent = ease((t - .8) / .18);
      floor(); caster(-76, spent); arm(-64, 40, -52, 8 + spent * 44);
      [[-30, 44], [34, 62], [82, 36]].forEach(([x, h]) => poly([[x - 16, 70], [x - 16, 70 - h * .6], [x, 70 - h], [x + 16, 70 - h * .6], [x + 16, 70]], .08));
      person(8, 50, 20, .1 + snow * .3);
      const drift = [[-52, 70]]; for (let x = -52; x <= 100; x += 8) drift.push([x, 70 - snow * (22 + 8 * Math.sin(x / 17))]); drift.push([100, 70]);
      poly(drift, .22, 1.8);
      spikes(56, 70 - snow * 16, 46 * snow, 3, 16);
      for (let i = 0; i < 34; i++) flake(rnd(i) * 196 - 92, (rnd(i + 50) * 130 + t * (110 + rnd(i + 9) * 80)) % 130 - 60, snow * (3 + i % 3 * 2));
    } }
],
Water: [
  { name: 'Pressure-jet cutter', text: 'One thing: a thin, hard jet of water cuts through a single object.',
    draw(t) {
      const jet = ease((t - .25) / .25), split = ease((t - .6) / .2);
      floor(); caster(-72); arm(-60, 40, -42, 34);
      poly([[34, 4], [70, 4], [70, 34 - split * 2], [34, 34 - split * 2]], .2);
      g.save(); g.translate(split * 16, split * 30); g.translate(52, 20); g.rotate(split * .4); g.translate(-52, -20); poly([[34, -30], [70, -30], [70, 2], [34, 2]], .2); g.restore();
      line([[52, 34], [52, 70]], 3);
      if (jet > 0 && split < .9) { const end = -42 + jet * 130; line([[-42, 34], [end, 3]], 3.6); line([[-42, 34], [end, 3]], 9, .2); for (let i = 0; i < 9 && jet > .7; i++) drop(34 + Math.cos(i * 2.1) * (8 + (t * 90 + i * 5) % 22), 6 + Math.sin(i * 2.1) * (8 + (t * 90 + i * 5) % 22), 4); }
    } },
  { name: 'Whirlpool trap', text: 'One area: a spinning pool pulls in everyone standing in it.',
    draw(t) {
      const open = ease((t - .15) / .3), pull = ease((t - .45) / .35);
      floor(); caster(-80); arm(-68, 40, -52, 30);
      for (let i = 0; i < 5; i++) { const r = (52 - i * 10) * open; oval(24, 64, r, r * .3, .07, 1.6, 1, t * 14 + i, t * 14 + i + 5); }
      [0, 2.1, 4.2].forEach((u, i) => { const v = u + pull * 5, r = 46 * (1 - pull * .75); person(24 + Math.cos(v) * r, 48 + Math.sin(v) * r * .25 + pull * 10, 18 * (1 - pull * .35), .1, 1 - pull * .3, Math.sin(v) * pull * .7); });
      for (let i = 0; i < 12; i++) { const v = i * .52 + t * 14; drop(24 + Math.cos(v) * 56 * open, 64 + Math.sin(v) * 17 * open - 4, 4 * open); }
    } },
  { name: 'Tidal wave', text: 'A whole scene: a wall of water sweeps across everything ahead.',
    cost: 'It needs a large body of water nearby, and you cannot steer it once it breaks.',
    draw(t) {
      const rise = ease((t - .1) / .35), run = ease((t - .42) / .35), x = -58 + run * 120;
      floor(); caster(-84); arm(-72, 40, -62, 40 - rise * 34); arm(-96, 40, -106, 40 - rise * 34);
      [[-4, 30], [40, 48], [86, 26]].forEach(([hx, h], i) => { const hit = clamp((x + 30 - hx) / 30); g.save(); g.translate(hx, 70); g.rotate(hit * .5); g.translate(-hx, -70); poly([[hx - 13, 70], [hx - 13, 70 - h], [hx, 56 - h], [hx + 13, 70 - h], [hx + 13, 70]], .12, 1.6, 1 - hit * .4); g.restore(); });
      const h = 8 + rise * 92;
      g.beginPath(); g.moveTo(-64, 70); g.bezierCurveTo(x - 30, 70 - h * .1, x - 22, 70 - h, x + 8, 70 - h); g.bezierCurveTo(x + 40, 70 - h, x + 44, 70 - h * .6, x + 22, 70 - h * .58); g.bezierCurveTo(x + 36, 70 - h * .78, x + 8, 70 - h * .86, x + 4, 70 - h * .6); g.bezierCurveTo(x + 2, 70 - h * .25, x + 18, 70 - h * .08, x + 40, 70); g.closePath(); paint(.42, 2);
      for (let i = 1; i < 4; i++) line([[-64 + i * 8, 70], [x - 20 + i * 4, 70 - h * (.18 * i)], [x, 70 - h * (.9 - i * .14)]], 1, .5);
      for (let i = 0; i < 10; i++) drop(x + 24 + (i * 17) % 30, 70 - h * (.3 + (i % 5) * .16) + Math.sin(t * 30 + i) * 4, 5 * rise);
    } }
],
Air: [
  { name: 'Gale blast', text: 'One thing: a hard gust knocks a single target off their feet.',
    draw(t) {
      const gust = ease((t - .25) / .25), blown = ease((t - .48) / .3);
      floor(); caster(-70); arm(-58, 40, -40, 38);
      person(20 + blown * 30, 40 - Math.sin(blown * Math.PI) * 30, 30, .1, 1, blown * .9);
      for (let i = 0; i < 5; i++) { const y = 14 + i * 12, end = -36 + gust * (72 + blown * 50 + (i % 2) * 14); if (gust > 0 && t < .85) { line([[-38, 38 + (i - 2) * 3], [end - 20, y], [end, y]], 1.8, .8); oval(end, y - 5, 5, 5, 0, 1.8, .8, -1.2, 1.57); } }
    } },
  { name: 'Vacuum pocket', text: 'One area: pull the air out of a space so sound and flame die inside it.',
    draw(t) {
      const void_ = ease((t - .25) / .35);
      floor(); caster(-80); arm(-68, 40, -52, 28);
      oval(30, 30, 58 * void_, 58 * void_, .05, 2.4);
      [6, 54].forEach(x => person(x, 48, 20, .1, 1, void_ * (x < 30 ? -.3 : .3)));
      flame(30, 70, 30 * (1 - void_), t, .6);
      for (let i = 0; i < 14; i++) { const u = i * .449, r = 88 - ((t * 120 + i * 9) % 40); if (t > .2 && t < .7) line([[30 + Math.cos(u) * r, 30 + Math.sin(u) * r], [30 + Math.cos(u) * (r + 12), 30 + Math.sin(u) * (r + 12)]], 1.4, .7); }
      for (let i = 0; i < 3; i++) oval(6, 20, 8 + i * 7, undefined, 0, 1.2, (1 - void_) * .8, -.9, .9);
    } },
  { name: 'Tornado spin', text: 'A whole scene: a twister tears across the ground and lifts what it meets.',
    cost: 'You are left breathless and cannot act while you recover.',
    draw(t) {
      const grow = ease((t - .12) / .3), march = ease((t - .38) / .38), spent = ease((t - .8) / .18), eye = -34 + march * 90;
      floor(); caster(-80, spent); arm(-68, 40, -56, 6 + spent * 48);
      for (let j = 0; j < 11 && grow > 0; j++) { const y = 68 - j * 12 * grow, r = (5 + j * 4.6) * grow, sway = Math.sin(t * 16 + j * .6) * j * 1.3; oval(eye + sway, y, r, r * .24, .06, 1.7, .9, t * 24 + j, t * 24 + j + 5.2); }
      [6, 40, 74].forEach((x, i) => { const up = ease((eye + 22 - x) / 36); person(x + Math.sin(t * 20 + i * 2) * 20 * up, 50 - up * (40 + i * 18), 20 * (1 - up * .2), .1, 1, up * (3 + i)); });
      for (let i = 0; i < 12; i++) { const u = t * 20 + i * 1.7, r = (14 + i * 3) * grow; poly([[eye + Math.cos(u) * r, 60 - i * 9], [eye + Math.cos(u) * r + 6, 56 - i * 9], [eye + Math.cos(u) * r + 3, 64 - i * 9]], .5, 1, grow); }
    } }
],
Earth: [
  { name: 'Stone wall', text: 'One thing: a slab of rock shoots up and stops an attack.',
    draw(t) {
      const up = ease((t - .2) / .25), fly = clamp(t / .6), hit = ease((t - .6) / .2);
      floor(); caster(-70); arm(-58, 40, -44, 56 - up * 24);
      person(78, 40, 30, .1); arm(66, 40, 50, 36);
      const h = up * 84; poly([[-22, 70], [-24, 70 - h * .7], [-14, 70 - h], [4, 70 - h * .92], [8, 70 - h * .4], [6, 70]], .35, 2);
      line([[-14, 70 - h * .8], [-6, 70 - h * .5], [-12, 70 - h * .3]], 1.2, up);
      if (t < .6) { const x = 46 - fly * 34; poly([[x - 16, 30], [x, 24], [x + 6, 32], [x - 2, 38]], .7); line([[x + 8, 30], [x + 26, 30]], 1.4, .6); }
      else for (let i = 0; i < 7; i++) rock(14 + Math.cos(i - 1.5) * hit * 30, 30 + Math.sin(i - 1.5) * hit * 30 + hit * hit * 30, 4, i);
    } },
  { name: 'Sinkhole', text: 'One area: the ground opens and drops everyone standing on it.',
    draw(t) {
      const open = ease((t - .25) / .2), fall = ease((t - .42) / .35);
      caster(-80); arm(-68, 40, -54, 62);
      line([[-96, 70], [-24, 70]], 1.6, .7); line([[84, 70], [96, 70]], 1.6, .7);
      if (open < .05) line([[-24, 70], [84, 70]], 1.6, .7);
      poly([[-24, 70], [-12, 70 + open * 34], [10, 70 + open * 46], [44, 70 + open * 40], [68, 70 + open * 48], [84, 70]], .3, 2, open);
      [-2, 30, 62].forEach((x, i) => { const f = clamp(fall * 1.4 - i * .15); person(x, 48 + f * 44, 20 * (1 - f * .35), .1, 1 - f * .5, (i - 1) * f * .8 + f * .3); });
      for (let i = 0; i < 9; i++) rock(-16 + i * 12, 70 + open * ((t * 90 + i * 13) % 40), 4 * open, i);
    } },
  { name: 'Raise a mountain', text: 'A whole scene: the land itself rises and throws everything off it.',
    cost: 'You must stand with both feet planted, unable to move until it ends.',
    draw(t) {
      const up = ease((t - .2) / .55), shake = up > 0 && up < 1 ? Math.sin(t * 140) * 2 : 0;
      floor(); caster(-82); arm(-70, 40, -58, 40 - up * 34); arm(-94, 40, -106, 40 - up * 34);
      g.save(); g.translate(shake, 0);
      poly([[-54, 70], [-28, 70 - up * 52], [-12, 70 - up * 44], [22, 70 - up * 128], [40, 70 - up * 96], [56, 70 - up * 106], [100, 70]], .3, 2.2);
      line([[22, 70 - up * 128], [14, 70 - up * 86], [26, 70 - up * 66], [20, 70 - up * 30]], 1.2, up);
      g.restore();
      [-20, 34, 76].forEach((x, i) => { const s = clamp(up * 1.7 - .4 - i * .1), dir = i ? 1 : -1; person(x + dir * s * 26, 52 - up * [44, 100, 40][i] * .9 - Math.sin(s * Math.PI) * 14 + s * 26, 16, .1, 1, dir * s * 1.8); });
      for (let i = 0; i < 12; i++) rock(-44 + i * 12, 70 - up * ((i * 23) % 60) + ((t * 80 + i * 17) % 30), 3 + i % 3 * 2, i);
    } }
],
Metal: [
  { name: 'Chain lash', text: 'One thing: a chain whips out and yanks a weapon away.',
    draw(t) {
      const out = ease((t - .2) / .28), back = ease((t - .55) / .3);
      floor(); caster(-70); arm(-58, 40, -42, 34);
      person(58, 40, 30, .1, 1, -back * .15); arm(46, 40, 30, 30);
      const tip = [-42 + out * 68 - back * 56, 32 - Math.sin(out * Math.PI) * 20];
      for (let i = 0; i <= 11; i++) { const s = i / 11; oval(-42 + (tip[0] + 42) * s, 34 + (tip[1] - 34) * s + Math.sin(s * Math.PI) * (16 * (1 - back)) - Math.sin(s * 9 + t * 30) * 4 * (1 - out), i % 2 ? 6 : 4, i % 2 ? 3.5 : 5, 0, 1.8, out > 0 ? 1 : 0); }
      g.save(); g.translate(30 - back * 44, 30 - Math.sin(back * Math.PI) * 26 - back * 12); g.rotate(-back * 5.4); poly([[-4, 0], [-4, -30], [0, -40], [4, -30], [4, 0], [11, 0], [11, 5], [-11, 5], [-11, 0]], .6); line([[0, 5], [0, 14]], 3); g.restore();
    } },
  { name: 'Wire snare', text: 'One area: loops of wire rise and bind a whole group at once.',
    draw(t) {
      const rise = ease((t - .25) / .3), tight = ease((t - .55) / .22);
      floor(); caster(-80); arm(-68, 40, -54, 28);
      [-10, 28, 66].forEach(x => person(28 + (x - 28) * (1 - tight * .35), 48, 20, .1));
      for (let i = 0; i < 4; i++) oval(28, 70 - rise * (8 + i * 11), 58 - tight * 24, 10 - tight * 3, 0, 1.8, rise ? 1 : 0, t * 6 + i, t * 6 + i + 6);
      for (const x of [-34, 90]) { line([[x, 70], [x, 70 - rise * 52]], 3); oval(x, 70 - rise * 52, 4, 4, 1, 0, rise); }
    } },
  { name: 'Shrapnel storm', text: 'A whole scene: every scrap of metal tears loose and sweeps the field.',
    cost: 'It uses up the metal around you, including your own weapon.',
    draw(t) {
      const lift = ease((t - .1) / .3), fly = ease((t - .42) / .34), spent = ease((t - .82) / .16);
      floor(); caster(-80, spent); arm(-68, 40, -56, 8 + spent * 46);
      [6, 40, 74].forEach((x, i) => { const struck = clamp(fly * 2.4 - .5 - i * .4); person(x, 50, 20, .1, 1 - struck * .35, struck * .5); });
      for (let i = 0; i < 42; i++) {
        const from = [-90 + (i * 47) % 180, 68], hover = [-60 + (i * 31) % 70, -52 + (i * 19) % 80], to = [-20 + (i * 53) % 124, 68 - (i % 3) * 5];
        const f = clamp(fly * 1.5 - (i % 7) * .07), at = [0, 1].map(n => from[n] + (hover[n] - from[n]) * lift + (to[n] - hover[n]) * f);
        const u = f > 0 && f < 1 ? Math.atan2(to[1] - hover[1], to[0] - hover[0]) : i + t * 7 * (1 - f), len = 5 + i % 4 * 2, c = Math.cos(u) * len, s = Math.sin(u) * len;
        poly([[at[0] + c, at[1] + s], [at[0] - s * .3, at[1] + c * .3], [at[0] - c, at[1] - s], [at[0] + s * .3, at[1] - c * .3]], .75, 1);
      }
    } }
]
};

function drawLevel(canvas, power, level, t) {
  g = canvas.getContext('2d');
  ink = getComputedStyle(canvas).getPropertyValue('--c').trim() || '#a63d1c';
  g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = '#f6f1e7'; g.fillRect(0, 0, canvas.width, canvas.height);
  g.setTransform(canvas.width / 220, 0, 0, canvas.height / 220, canvas.width / 2, canvas.height * .41);
  g.lineJoin = g.lineCap = 'round';
  LEVELS[power][level].draw(t);
}
