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
  { name: 'Backdraft burst', text: 'A whole scene: let a starved fire gather, open the way, and it sweeps everything ahead.',
    cost: 'You are left drained and cannot make fire until you rest.',
    draw(t) {
      const open = ease((t - .42) / .1), sweep = ease((t - .46) / .24), shake = t < .42 ? Math.sin(t * 160) * t * 3 : 0;
      floor();
      g.save(); g.translate(shake, 0);
      g.beginPath(); g.moveTo(-96, 70); g.lineTo(-96, -10); g.lineTo(-64, -36); g.lineTo(-32, -10); g.lineTo(-32, 24); g.moveTo(-32, 70); g.lineTo(-96, 70); paint(.07, 2);
      line([[-32, 24], [-32 + open * 30, 24 + open * 4], [-32 + open * 30, 66 + open * 4], [-32, 70]], 2.4);
      for (let i = 0; i < 9; i++) oval(-84 + (i * 17) % 42, 56 - (i * 23) % 52, (3 + i % 3 * 3) * ease(t / .4) * (1 - sweep), undefined, .25, 1);
      if (!open) flame(-64, 68, 8 + Math.sin(t * 50) * 3, t);
      g.restore();
      const drained = ease((t - .75) / .18);       // the caster, safe on the roof, pays for it
      person(-64, -54, 18, .25, 1 - drained * .4, drained * .5);
      line([[-55, -52], [-44 + drained * -4, -62 + drained * 22]], 3.4, 1 - drained * .4);
      [6, 40, 74].forEach((x, i) => { const struck = clamp((sweep * 120 - 30 - x) / 20); person(x, 48, 22, .1, 1 - struck * .35, struck * .45); });
      if (!open) return;
      for (let i = 0; i < 10; i++) {
        const x = -24 + i * 11.6;
        if (x < -26 + sweep * 130) flame(x, 70, 20 + i * 6 + Math.sin(i * 2) * 8, t, .28 + (i % 3) * .2, 1, i);
      }
      for (let i = 0; i < 3; i++) oval(-32, 46, sweep * (50 + i * 36), undefined, 0, 1.6, (1 - i * .25) * (1 - clamp((t - .75) * 3)), -1.1, 1.1);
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
