// Three levels per power, drawn like the cards: fine lines, one colour, on a -110..110 square.
// Each scene: t from 0 to 1 = ready (to .25), action (to .65), result held.
// shortcut: only Fire has levels; other powers list their abilities without pictures.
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
] };

function drawLevel(canvas, power, level, t) {
  g = canvas.getContext('2d');
  ink = getComputedStyle(canvas).getPropertyValue('--c').trim() || '#a63d1c';
  g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = '#f6f1e7'; g.fillRect(0, 0, canvas.width, canvas.height);
  g.setTransform(canvas.width / 220, 0, 0, canvas.height / 220, canvas.width / 2, canvas.height * .41);
  g.lineJoin = g.lineCap = 'round';
  LEVELS[power][level].draw(t);
}
