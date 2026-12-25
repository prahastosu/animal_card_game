// Automatic players: node zoo/rules.test.js. A careful zoo must reach five stars; buying as much as possible must not.
const assert = require('assert'), { Zoo, KINDS, COLS, ROWS, GATE, DAY, LANDS, TERRAINS, SIZES } = require('./game.js');
const dice = s => () => (s = s * 16807 % 2147483647) / 2147483647, kind = n => KINDS.findIndex(k => k.name === n), X = 8, Z = 12; // the corner of a medium zoo
const road = z => { for (let y = 9; y < 21; y++) z.layPath(X + 13, Z + y); };

/** Pens in the order they are built: name, corner, corner, land, animals. Twelve kinds fit on a medium zoo. */
const PLAN = [['Zebra', 0, 10, 5, 15, 'savanna', 3], ['Red panda', 10, 10, 12, 15, 'forest', 1], ['Orangutan', 15, 0, 18, 8, 'jungle', 2], ['Tapir', 6, 10, 9, 15, 'jungle', 2], ['Lion', 19, 0, 22, 8, 'savanna', 2], ['Komodo dragon', 23, 10, 27, 15, 'jungle', 2],
  ['Penguin', 0, 17, 6, 20, 'snow', 5], ['Giraffe', 9, 0, 14, 8, 'savanna', 2], ['Panda', 14, 10, 17, 15, 'forest', 1], ['Tiger', 18, 10, 22, 15, 'jungle', 1], ['Polar bear', 23, 0, 27, 8, 'snow', 1], ['Elephant', 0, 0, 8, 8, 'savanna', 3]].map(([n, a, b, c, d, ...r]) => [n, a + X, b + Z, c + X, d + Z, ...r]);
const build = (z, [name, a, b, c, d, land, count]) => { const y = b === Z + 17 ? Z + 16 : Z + 9, k = kind(name); for (let x = Math.min(X + 13, a); x <= Math.max(X + 13, c); x++) z.layPath(x, y); assert.equal(z.addPen(a, b, c, d, land), '', name); const p = z.pens.at(-1); for (let n = 0; n < count; n++) assert.equal(z.buy(k, p), '', name); z.decorate(p); return p; };
const careful = (z, staff = true) => {
  let i = 0; road(z); return () => {
    const count = j => z.staff.filter(w => w.job === j).length; if (staff) { if (z.pens.length && count('keeper') < Math.ceil(z.pens.length / 3) && z.money > 100) z.hire('keeper'); if (z.pens.length > 2 && count('cleaner') < 1 + (z.pens.length > 7)) z.hire('cleaner'); }
    const s = PLAN[i]; if (!s) return; if (z.money < z.penCost(...s.slice(1, 6)) + KINDS[kind(s[0])].price * s[6] + 900) return; const p = build(z, s); assert(z.mood(p, kind(s[0])) >= 90, `${s[0]} ${z.mood(p, kind(s[0]))}: ${z.wishes(p, kind(s[0]))}`); i++;
  };
};
/** Always the dearest animal it can pay for, in any pen that takes it. */
const greedy = z => { road(z); let n = 0; return () => { if (z.pens.length < 12 && z.money > 700) { const x = X + (n % 2 ? 14 : 8), y = Z + 9 + (n >> 1) * 4; if (y + 3 < ROWS) z.addPen(x, y, x + 4, y + 3, Object.keys(LANDS)[n % 4]); n++; } for (const k of KINDS.map((_, i) => i).sort((a, b) => KINDS[b].price - KINDS[a].price)) for (const p of z.pens) if (z.money >= KINDS[k].price && !z.buy(k, p)) return; }; };
const play = (make, days, seed) => { const z = new Zoo(dice(seed)), act = make(z), log = []; let empty = 0, all = 0; for (let t = 0; t < days * DAY * 5; t++) { z.step(.2); if (t % 25 === 0) act(); assert(Number.isFinite(z.money) && z.money >= 0, 'money ' + z.money); if (z.stars > log.length) log.push(z.day); for (const p of z.pens) { all++; if (!p.food) empty++; } } return { z, log, hungry: empty / all }; };
const tell = (n, { z, log }) => console.log(n + ': stars on days', log.join(' ') || 'never', '| pens', z.pens.length, 'mood', z.happy, 'fame', z.fame.toFixed(2), 'guests', z.guests.length, 'litter', z.dirt, 'staff', z.staff.length, 'hungriest pen', Math.min(...z.pens.map(p => p.food)).toFixed(2), 'money', Math.round(z.money), 'last day', z.yesterday);

if (require.main === module) {
  const good = [1, 2].map(s => play(careful, 90, s)), alone = play(z => careful(z, false), 60, 1), bad = [1, 2].map(s => play(greedy, 90, s)), idle = play(z => () => {}, 30, 1);
  for (const g of good) tell('careful', g); tell('no staff', alone); for (const g of bad) tell('greedy', g);
  for (const { z, log, hungry } of good) { assert.equal(z.stars, 5); assert(log[4] >= 20 && log[4] <= 70, 'five stars on day ' + log[4]); assert(z.dirt < 15 && hungry < .002, 'pens without food ' + hungry); }
  assert(alone.z.stars < 3, 'a zoo without workers must not do well'); for (const { z } of bad) assert(z.stars < 2); assert(idle.z.money >= 4000 && idle.z.stars === 0);

  // a saved zoo comes back the same, though dung may lie elsewhere; a broken one does no harm; the first pilot's zoos still open, with everybody happy
  const z = good[0].z, copy = Zoo.load(JSON.parse(JSON.stringify(z.save())), dice(3)); assert.deepStrictEqual(copy.save(), z.save());
  for (const d of [null, {}, { v: 2, path: 'x', pens: [] }, { ...z.save(), pens: 7 }, { ...z.save(), v: 1 }]) assert.equal(Zoo.load(d), null);
  const at = [X, Z, X + 4, Z + 4], odd = Zoo.load({ ...z.save(), money: 'lots', fame: 1 / 0, area: 'x', terrain: 'constructor', staff: ['toString', 5], soil: 7, pens: [[0, 0, 99, 99, 'snow', []], [...at, 'constructor', []], [...at, 'snow', ['x', 99, -1, 9], [['ball', X, Z], ['toString', X, Z], 5, ['rock', 'a', Z]], 'much', 1e9, 'q'], 5] }); assert.equal(odd.pens.length, 1); assert.deepStrictEqual(odd.pens[0].animals.map(a => a.kind), [9]); assert.equal(odd.pens[0].things.length, 1); assert.equal(odd.money, 4200); assert.equal(odd.staff.length, 0);
  const v1 = { v: 1, money: 777, day: 9, fame: .8, path: Array.from({ length: 588 }, (_, i) => i % 28 === 13 && i >= 9 * 28 || (i / 28 | 0) === 9 ? 1 : 0).join(''), pens: [[0, 0, 8, 8, 'savanna', true, [0, 0, 0]], [0, 10, 5, 15, 'savanna', false, [2, 2, 2]]] }, up = Zoo.load(v1); assert.deepStrictEqual([up.pens.length, up.money, up.day, up.staff.length], [2, 777, 9, 2]); assert(up.happy > 85 && up.pens.every(p => p.open), 'old zoo ' + up.happy);
  // hunters scare prey, and visitors do not see a pen without a path
  const y = new Zoo(dice(5)); y.money = 1e6; road(y); y.addPen(16, 22, 20, 27, 'savanna'); y.addPen(22, 22, 26, 27, 'savanna'); for (let i = 0; i < 3; i++) y.buy(kind('Zebra'), y.pens[0]); const calm = y.pens[0].moods[2]; y.buy(kind('Lion'), y.pens[1]); assert(y.pens[0].moods[2] < calm); assert.notEqual(y.buy(kind('Lion'), y.pens[0]), '');
  y.addPen(8, 12, 13, 17, 'forest'); y.buy(kind('Red panda'), y.pens[2]); assert(!y.pens[2].open && y.shown.size === 2);
  // a pen grows for the price of the new tiles, keeps what is in it, and never runs over a path or another pen
  const g = new Zoo(dice(9)); g.money = 1e5; g.addPen(10, 14, 14, 19, 'savanna'); g.addPen(18, 14, 20, 18, 'snow'); g.layPath(12, 22); const pen = g.pens[0]; for (let i = 0; i < 3; i++) g.buy(kind('Zebra'), pen); g.decorate(pen); const before = g.money, things = pen.things.length;
  assert.notEqual(g.growPen(pen, 18, 16), ''); assert.notEqual(g.growPen(pen, 12, 22), ''); assert.notEqual(g.growPen(pen, 7, 16), ''); assert.equal(g.money, before); assert.equal(g.growPen(pen, 17, 20), ''); assert.equal(before - g.money, g.penCost(10, 14, 17, 20, 'savanna') - g.penCost(10, 14, 14, 19, 'savanna')); assert(pen.things.length === things && pen.animals.length === 3);
  // decorating: everything can be taken back for the full price, and what stands in the way changes the route
  const e = new Zoo(dice(2)); e.money = 1e4; e.addPen(10, 14, 17, 21, 'jungle'); const q = e.pens[0], m0 = e.money; for (let x = 10; x < 17; x++) assert.equal(e.place('rock', x, 18), ''); assert.notEqual(e.place('rock', 12, 18), ''); assert.notEqual(e.paint(12, 18, 1), ''); assert.notEqual(e.place('shelter', 17, 20), ''); const h = e.home(q, -1), way = h.route([-22, 1.5], [-22, 7.5]); assert(way.length > 1 && way.some(p => p[0] > -12), 'the way must go around the rocks'); for (let x = 10; x < 17; x++) e.clear(x, 18); assert.equal(e.money, m0); assert.equal(e.home(q, -1).route([-22, 1.5], [-22, 7.5]).length, 1);
  // every kind can be made happy on every terrain, in a pen of a fair size
  for (const [i, k] of KINDS.entries()) for (const size of [Math.max(5, Math.ceil(Math.sqrt(k.space * k.herd[0])))]) { const t = new Zoo(dice(i + 1), { terrain: Object.keys(TERRAINS)[i % 4] }); t.money = 1e5; for (let x = 0; x <= size; x++) t.layPath(9 + x, 13 + size); assert.equal(t.addPen(9, 13, 8 + size, 12 + size, k.land), ''); const p = t.pens[0]; for (let n = 0; n < k.herd[0]; n++) assert.equal(t.buy(i, p), '', k.name); t.decorate(p); assert(t.mood(p, i) >= 95, `${k.name} ${t.mood(p, i)}: ${t.wishes(p, i)}`); if (k.swim) assert(t.home(p, i).canSwim, k.name); }
  // sizes, water and more land: the gate can be reached, a river needs a bridge, land grows until the map ends
  for (const size in SIZES) for (const water of ['none', 'lake', 'river']) for (const flip of [false, true]) { const t = new Zoo(dice(1), { size, water, flip }); assert(!t.wild[GATE[1] * COLS + GATE[0]] && t.inside(...GATE)); t.money = 1e7; const wet = t.wild.findIndex((v, i) => v && t.inside(i % COLS, i / COLS | 0)); assert.equal(wet >= 0, water !== 'none', size + water); if (wet >= 0) { const m = t.money; t.layPath(wet % COLS, wet / COLS | 0); assert.equal(m - t.money, 30); } for (const s of ['west', 'north', 'east']) while (!t.buyLand(s)); assert.deepStrictEqual(t.area, { x0: 0, z0: 0, x1: COLS - 1, z1: ROWS - 1 }); }
  console.log('rules ok');
}
module.exports = { careful, PLAN, build, road };
