// Furniture catalogue. Each item is a list of simple parts in mm; the 2D symbol, the picture in the list
// and the 3D model are all drawn from the same parts.
// Part: [shape, material, x0, x1, y0, y1, z0, z1]. y is up, the back of the item is at -z.
// Shapes: b box, r soft-edged box, c upright cylinder, o ball.
const Items = (() => {
  const PAINT = ['#5b7fb5', '#c9694f', '#7d9b76', '#e0b04c', '#8c7bb0', '#d9d4ca', '#4b5057', '#b98350'];
  const PAINT_NAMES = ['Biru', 'Bata', 'Hijau', 'Kuning', 'Ungu', 'Krem', 'Abu tua', 'Kayu'];
  const ROLES = { wood: '#b98350', dark: '#3b4046', white: '#f6f5f1', metal: '#b4bac1', green: '#5f9a50', clay: '#c26a45', glow: '#ffeab5', glass: '#a9d3e4', stone: '#d5d2ca' };
  const legs = (w, d, h, m = 'wood', t = 50) => [-1, 1].flatMap(i => [-1, 1].map(j => ['b', m, i * w / 2 - (i > 0 ? t : 0), i * w / 2 + (i < 0 ? t : 0), 0, h, j * d / 2 - (j > 0 ? t : 0), j * d / 2 + (j < 0 ? t : 0)]));
  const box = (m, w, d, y0, y1, s = 'b') => [s, m, -w / 2, w / 2, y0, y1, -d / 2, d / 2];
  const bed = pillows => (w, d) => [
    box('wood', w, d, 60, 260), ['b', 'wood', -w / 2, w / 2, 0, 950, -d / 2, -d / 2 + 60],
    ['r', 'white', -w / 2 + 30, w / 2 - 30, 260, 480, -d / 2 + 70, d / 2 - 20], ['r', 'main', -w / 2 + 10, w / 2 - 10, 300, 510, -d / 2 + 750, d / 2 - 5],
    ...Array.from({ length: pillows }, (_, i) => { const k = (w - 100) / pillows, x = -w / 2 + 50 + i * k; return ['r', 'white', x + 30, x + k - 30, 470, 590, -d / 2 + 130, -d / 2 + 520]; })];
  const seat = n => (w, d) => [
    ['r', 'main', -w / 2, w / 2, 90, 400, -d / 2, d / 2], ['r', 'main', -w / 2, w / 2, 120, 820, -d / 2, -d / 2 + 230],
    ['r', 'main', -w / 2, -w / 2 + 180, 120, 600, -d / 2, d / 2], ['r', 'main', w / 2 - 180, w / 2, 120, 600, -d / 2, d / 2],
    ...Array.from({ length: n }, (_, i) => { const k = (w - 360) / n, x = -w / 2 + 180 + i * k; return ['r', 'main', x + 8, x + k - 8, 380, 500, -d / 2 + 210, d / 2 + 5]; }), ...legs(w - 80, d - 80, 90, 'dark')];
  const counter = top => (w, d) => [box('main', w, d - 40, 80, 860), box('dark', w - 20, d - 120, 0, 80), box('stone', w, d, 860, 900),
    ...Array.from({ length: Math.max(1, Math.round(w / 600)) }, (_, i, n = Math.max(1, Math.round(w / 600))) => { const x = -w / 2 + (i + 0.5) * w / n; return ['b', 'metal', x - 70, x + 70, 760, 775, d / 2 - 20, d / 2 + 5]; }), ...top(w, d)];
  const chair = (w, d) => [...legs(w, d, 440), ['r', 'main', -w / 2, w / 2, 430, 480, -d / 2, d / 2], ['r', 'main', -w / 2, w / 2, 560, 900, -d / 2, -d / 2 + 45], ['b', 'wood', -w / 2, -w / 2 + 40, 440, 880, -d / 2, -d / 2 + 40], ['b', 'wood', w / 2 - 40, w / 2, 440, 880, -d / 2, -d / 2 + 40]];
  const doors = (w, d, h, n) => Array.from({ length: n }, (_, i) => { const k = w / n, x = -w / 2 + i * k; return [['b', 'main', x + 6, x + k - 6, 70, h - 20, d / 2 - 20, d / 2], ['b', 'metal', x + (i % 2 ? 40 : k - 60), x + (i % 2 ? 60 : k - 40), h * 0.42, h * 0.55, d / 2, d / 2 + 25]]; }).flat();

  // name, group, width, depth, height, default colour, back: turns its back to a nearby wall
  const item = (name, group, w, d, h, color, back, parts) => ({ name, group, w, d, h, color, back, parts });
  const catalog = {
    bed1: item('Kasur 1 orang', 'Kamar', 1000, 2050, 950, 0, true, bed(1)),
    bed2: item('Kasur 2 orang', 'Kamar', 1700, 2100, 950, 1, true, bed(2)),
    wardrobe: item('Lemari', 'Kamar', 1500, 600, 2000, 5, true, (w, d) => [box('wood', w, d - 20, 0, 2000), ...doors(w, d, 2000, Math.max(1, Math.round(w / 500)))]),
    night: item('Nakas', 'Kamar', 450, 400, 500, 7, true, (w, d) => [box('wood', w, d - 20, 60, 500), ...legs(w, d - 20, 60), ['b', 'main', -w / 2 + 15, w / 2 - 15, 90, 275, d / 2 - 20, d / 2], ['b', 'main', -w / 2 + 15, w / 2 - 15, 290, 475, d / 2 - 20, d / 2], ['c', 'white', -70, 70, 500, 640, -70, 70], ['c', 'glow', -110, 110, 640, 820, -110, 110]]),
    desk: item('Meja belajar', 'Kamar', 1200, 600, 750, 7, true, (w, d) => [...legs(w, d, 710, 'dark'), box('main', w, d, 710, 750), ['b', 'dark', -260, 260, 850, 1160, -d / 2 + 90, -d / 2 + 115], ['b', 'dark', -90, 90, 750, 765, -d / 2 + 40, -d / 2 + 200], ['b', 'dark', -20, 20, 760, 900, -d / 2 + 75, -d / 2 + 92], ['b', 'white', -200, 200, 750, 768, 20, 150]]),
    sofa: item('Sofa', 'Ruang tamu', 2100, 900, 820, 2, true, seat(3)),
    armchair: item('Kursi santai', 'Ruang tamu', 900, 850, 820, 3, true, seat(1)),
    coffee: item('Meja tamu', 'Ruang tamu', 1000, 550, 400, 7, false, (w, d) => [...legs(w, d, 360, 'dark'), box('main', w, d, 360, 400), box('wood', w - 100, d - 100, 130, 150)]),
    tv: item('TV dan rak', 'Ruang tamu', 1600, 400, 1250, 7, true, (w, d) => [box('main', w, d, 80, 450), ...legs(w, d, 80, 'dark'), ['b', 'dark', -620, 620, 520, 1240, -40, 0], ['b', 'dark', -200, 200, 450, 465, -120, 90], ['b', 'dark', -40, 40, 460, 540, -35, -5]]),
    shelf: item('Rak buku', 'Ruang tamu', 900, 320, 1800, 7, true, (w, d) => [['b', 'main', -w / 2, -w / 2 + 25, 0, 1800, -d / 2, d / 2], ['b', 'main', w / 2 - 25, w / 2, 0, 1800, -d / 2, d / 2], ['b', 'main', -w / 2, w / 2, 0, 1800, -d / 2, -d / 2 + 15],
      ...[0, 1, 2, 3, 4, 5].map(i => box('main', w, d, i * 355, i * 355 + 25)), ...[0, 1, 2, 3, 4].flatMap(i => ['clay', 'white', 'green', 'dark'].map((m, j) => { const x = -w / 2 + 50 + ((j * 2 + i) % 5) * (w - 100) / 5.4; return ['b', m, x, x + w * 0.13, i * 355 + 25, i * 355 + 240 + (i * j % 3) * 25, -d / 2 + 30, d / 2 - 60]; }))]),
    rug: item('Karpet', 'Ruang tamu', 2000, 1400, 12, 1, false, (w, d) => [box('main', w, d, 0, 8), box('white', w - 200, d - 200, 8, 11), box('main', w - 280, d - 280, 11, 14)]),
    lamp: item('Lampu lantai', 'Ruang tamu', 400, 400, 1600, 3, false, w => [['c', 'dark', -w * 0.35, w * 0.35, 0, 25, -w * 0.35, w * 0.35], ['c', 'dark', -15, 15, 25, 1300, -15, 15], ['c', 'glow', -w / 2, w / 2, 1300, 1600, -w / 2, w / 2]]),
    plant: item('Tanaman', 'Ruang tamu', 500, 500, 1250, 1, false, w => [['c', 'main', -w * 0.3, w * 0.3, 0, 350, -w * 0.3, w * 0.3], ['c', 'wood', -20, 20, 350, 700, -20, 20], ['o', 'green', -w / 2, w * 0.3, 550, 1050, -w / 2, w * 0.3], ['o', 'green', -w * 0.25, w / 2, 750, 1250, -w * 0.3, w / 2]]),
    counter: item('Meja dapur', 'Dapur', 1200, 600, 900, 5, true, counter(() => [])),
    sink: item('Bak cuci piring', 'Dapur', 1000, 600, 900, 5, true, counter((w, d) => [['b', 'metal', -230, 230, 900, 906, -d / 2 + 130, d / 2 - 80], ['b', 'dark', -200, 200, 906, 908, -d / 2 + 160, d / 2 - 110], ['c', 'metal', -15, 15, 900, 1150, -d / 2 + 60, -d / 2 + 90], ['b', 'metal', -12, 12, 1130, 1150, -d / 2 + 70, -d / 2 + 230]])),
    stove: item('Kompor', 'Dapur', 600, 600, 900, 6, true, counter((w, d) => [box('dark', w - 60, d - 100, 900, 915), ...[-1, 1].map(i => ['c', 'metal', i * w / 4 - 95, i * w / 4 + 95, 915, 940, -95, 95])])),
    fridge: item('Kulkas', 'Dapur', 650, 680, 1750, 5, true, (w, d) => [box('main', w, d - 40, 0, 1750), ['b', 'main', -w / 2 + 4, w / 2 - 4, 30, 1130, d / 2 - 40, d / 2], ['b', 'main', -w / 2 + 4, w / 2 - 4, 1145, 1740, d / 2 - 40, d / 2], ['b', 'metal', w / 2 - 70, w / 2 - 45, 700, 1080, d / 2, d / 2 + 30], ['b', 'metal', w / 2 - 70, w / 2 - 45, 1190, 1450, d / 2, d / 2 + 30]]),
    dining: item('Meja makan', 'Dapur', 1400, 800, 750, 7, false, (w, d) => [...legs(w - 80, d - 80, 710), box('main', w, d, 710, 750), ['c', 'white', -110, 110, 750, 800, -110, 110]]),
    chair: item('Kursi', 'Dapur', 430, 450, 900, 2, false, chair),
    toilet: item('Kloset duduk', 'Kamar mandi', 400, 680, 800, 5, true, (w, d) => [['r', 'white', -w / 2, w / 2, 350, 800, -d / 2, -d / 2 + 190], ['c', 'white', -w * 0.32, w * 0.32, 0, 380, -d / 2 + 200, d / 2 - 80], ['c', 'white', -w / 2, w / 2, 380, 430, -d / 2 + 170, d / 2], ['c', 'stone', -w * 0.33, w * 0.33, 430, 434, -d / 2 + 250, d / 2 - 70]]),
    basin: item('Wastafel', 'Kamar mandi', 600, 480, 1800, 7, true, (w, d) => [box('main', w, d - 30, 200, 760), ['r', 'white', -w / 2, w / 2, 760, 880, -d / 2, d / 2], ['c', 'stone', -w * 0.33, w * 0.33, 880, 884, -d * 0.25, d * 0.38], ['c', 'metal', -14, 14, 880, 1040, -d / 2 + 45, -d / 2 + 73], ['b', 'glass', -w / 2, w / 2, 1150, 1800, -d / 2, -d / 2 + 20]]),
    shower: item('Pancuran', 'Kamar mandi', 900, 900, 2000, 5, true, (w, d) => [box('stone', w, d, 0, 50), ['b', 'glass', w / 2 - 15, w / 2, 50, 1950, -d / 2, d / 2], ['c', 'metal', -14, 14, 900, 2000, -d / 2 + 30, -d / 2 + 58], ['b', 'metal', -12, 12, 1975, 2000, -d / 2 + 40, -d / 2 + 300], ['c', 'metal', -100, 100, 1955, 1975, -d / 2 + 200, -d / 2 + 400]]),
    tub: item('Bak rendam', 'Kamar mandi', 1600, 750, 560, 5, true, (w, d) => [['r', 'white', -w / 2, w / 2, 0, 560, -d / 2, d / 2], ['r', 'glass', -w / 2 + 80, w / 2 - 80, 480, 566, -d / 2 + 80, d / 2 - 80], ['b', 'metal', -w / 2 + 25, -w / 2 + 160, 640, 665, -12, 12], ['c', 'metal', -w / 2 + 20, -w / 2 + 45, 555, 665, -12, 12]]),
    washer: item('Mesin cuci', 'Kamar mandi', 600, 600, 850, 5, true, (w, d) => [['r', 'white', -w / 2, w / 2, 0, 850, -d / 2, d / 2 - 20], ['b', 'metal', -w / 2 + 20, w / 2 - 20, 720, 820, d / 2 - 22, d / 2 - 12], ['b', 'dark', -170, 170, 210, 550, d / 2 - 22, d / 2 - 5], ['b', 'glass', -130, 130, 250, 510, d / 2 - 5, d / 2]]),
    stairs: item('Tangga', 'Lainnya', 1000, 3000, 3150, 7, false, (w, d, h) => { const n = Math.round(h / 185); return Array.from({ length: n }, (_, i) => ['b', 'main', -w / 2, w / 2, Math.max(0, i * h / n - 160), (i + 1) * h / n, d / 2 - (i + 1) * d / n, d / 2 - i * d / n]); }),
    car: item('Mobil', 'Lainnya', 1750, 4200, 1500, 1, false, (w, d) => [['r', 'main', -w / 2, w / 2, 280, 880, -d / 2, d / 2], ['r', 'dark', -w / 2 + 110, w / 2 - 110, 800, 1420, -d * 0.36, d * 0.2], ['r', 'main', -w / 2 + 130, w / 2 - 130, 1380, 1480, -d * 0.32, d * 0.12],
      ...[-1, 1].flatMap(i => [-0.3, 0.3].map(j => ['r', 'dark', i > 0 ? w / 2 - 210 : -w / 2 - 10, i > 0 ? w / 2 + 10 : -w / 2 + 210, 0, 640, j * d - 320, j * d + 320])), ...[-1, 1].map(i => ['b', 'glow', i * w * 0.33 - 150, i * w * 0.33 + 150, 560, 700, d / 2 - 20, d / 2 + 5])]),
    tree: item('Pohon', 'Lainnya', 2400, 2400, 4200, 2, false, w => [['c', 'wood', -110, 110, 0, 1900, -110, 110], ['o', 'green', -w / 2, w * 0.3, 1400, 3200, -w / 2, w * 0.3], ['o', 'green', -w * 0.3, w / 2, 1700, 3500, -w * 0.25, w / 2], ['o', 'green', -w * 0.33, w * 0.33, 2500, 4200, -w * 0.33, w * 0.33]]),
  };

  const parts = (it, rise) => catalog[it.type].parts(it.w, it.d, rise);
  const tint = (role, color) => role === 'main' ? PAINT[color] : ROLES[role];
  const shade = (hex, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(hex.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');

  // Picture for the list: the parts as little isometric blocks, drawn back to front.
  function picture(canvas, type) {
    const k = catalog[type], c = canvas.getContext('2d'), list = k.parts(k.w, k.d, k.h);
    const X = (x, z) => (x - z) * 0.87, Y = (x, y, z) => (x + z) * 0.5 - y;
    const wide = (k.w + k.d) * 0.87, tall = (k.w + k.d) * 0.5 + k.h, s = Math.min(canvas.width / wide, canvas.height / tall) * 0.92;
    c.translate(canvas.width / 2, canvas.height / 2 + k.h / 2 * s);
    const face = (pts, fill) => { c.beginPath(); pts.forEach(([x, y, z], i) => c[i ? 'lineTo' : 'moveTo'](X(x, z) * s, Y(x, y, z) * s)); c.closePath(); c.fillStyle = c.strokeStyle = fill; c.lineWidth = 0.6; c.fill(); c.stroke(); };
    for (const [shape, role, x0, x1, y0, y1, z0, z1] of [...list].sort((a, b) => a[4] + a[5] + (a[2] + a[3] + a[6] + a[7]) * 0.5 - b[4] - b[5] - (b[2] + b[3] + b[6] + b[7]) * 0.5)) {
      const col = tint(role, k.color);
      if (shape === 'o') { c.beginPath(); c.ellipse(X((x0 + x1) / 2, (z0 + z1) / 2) * s, Y((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * s, (x1 - x0) * 0.52 * s, (y1 - y0) * 0.52 * s, 0, 0, 7); c.fillStyle = col; c.fill(); c.strokeStyle = shade(col, 0.8); c.lineWidth = 1; c.stroke(); continue; }
      face([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], col);
      face([[x0, y1, z1], [x1, y1, z1], [x1, y0, z1], [x0, y0, z1]], shade(col, 0.86));
      face([[x1, y1, z0], [x1, y1, z1], [x1, y0, z1], [x1, y0, z0]], shade(col, 0.7));
    }
  }
  return { catalog, parts, tint, picture, PAINT, PAINT_NAMES, ROLES };
})();
if (typeof module !== 'undefined') module.exports = Items;
