// Automatic players: node zoo/rules.test.js. A careful zoo must reach five stars; buying as much as possible must not.
const assert = require('assert'), { Zoo, KINDS, COLS, ROWS, GATE, DAY } = require('./game.js');
const dice = s => () => (s = s * 16807 % 2147483647) / 2147483647, kind = n => KINDS.findIndex(k => k.name === n);
const road = z => { for (let y = 9; y < ROWS; y++) z.layPath(13, y); };

/** Pens in the order they are built: name, corner, corner, land, pool, animals. All twelve kinds fit on the land. */
const PLAN = [['Zebra', 0, 10, 5, 15, 'savanna', 0, 3], ['Red panda', 10, 10, 12, 15, 'forest', 0, 1], ['Orangutan', 15, 0, 18, 8, 'jungle', 0, 2], ['Tapir', 6, 10, 9, 15, 'jungle', 1, 2], ['Lion', 19, 0, 22, 8, 'savanna', 0, 2], ['Komodo dragon', 23, 10, 27, 15, 'jungle', 1, 2],
  ['Penguin', 0, 17, 6, 20, 'snow', 1, 5], ['Giraffe', 9, 0, 14, 8, 'savanna', 0, 2], ['Panda', 14, 10, 17, 15, 'forest', 0, 1], ['Tiger', 18, 10, 22, 15, 'jungle', 1, 1], ['Polar bear', 23, 0, 27, 8, 'snow', 1, 1], ['Elephant', 0, 0, 8, 8, 'savanna', 1, 3]];
const careful = z => {
  let i = 0; road(z); return () => {
    const s = PLAN[i]; if (!s) return; const k = kind(s[0]), cost = Zoo.penCost(...s.slice(1, 6)) + (s[6] ? 250 : 0) + KINDS[k].price * s[7] + 300; if (z.money < cost) return;
    const y = s[2] >= 17 ? 16 : 9; for (let x = Math.min(13, s[1]); x <= Math.max(13, s[3]); x++) z.layPath(x, y);
    assert.equal(z.addPen(...s.slice(1, 6)), '', s[0]); const p = z.pens.at(-1); if (s[6]) assert.equal(z.digPool(p), '', s[0]); for (let n = 0; n < s[7]; n++) assert.equal(z.buy(k, p), '', s[0]); i++;
  };
};
/** Always the dearest animal it can pay for, in any pen that takes it. */
const greedy = z => { road(z); let n = 0; return () => { if (z.pens.length < 12 && z.money > 700) { const x = n % 2 ? 14 : 8, y = 9 + (n >> 1) * 4; if (y + 3 < ROWS) z.addPen(x, y, x + 4, y + 3, Object.keys({ savanna: 1, jungle: 1, forest: 1, snow: 1 })[n % 4]); n++; } for (const k of KINDS.map((_, i) => i).sort((a, b) => KINDS[b].price - KINDS[a].price)) for (const p of z.pens) if (z.money >= KINDS[k].price && !z.buy(k, p)) return; }; };
const play = (make, days, seed) => { const z = new Zoo(dice(seed)), act = make(z), log = []; for (let t = 0; t < days * DAY * 5; t++) { z.step(.2); if (t % 25 === 0) act(); assert(Number.isFinite(z.money) && z.money >= 0, 'money ' + z.money); if (z.stars > log.length) log.push(z.day); } return { z, log }; };

if (require.main === module) {
  const good = [1, 2, 3].map(s => play(careful, 90, s)), bad = [1, 2, 3].map(s => play(greedy, 90, s)), idle = play(z => () => {}, 30, 1);
  for (const { z, log } of good) console.log('careful: stars on days', log.join(' '), '| pens', z.pens.length, 'mood', z.happy, 'fame', z.fame.toFixed(2), 'guests', z.guests.length, 'money', Math.round(z.money), 'last day', z.yesterday);
  for (const { z, log } of bad) console.log('greedy:  stars on days', log.join(' ') || 'never', '| animals', z.pens.reduce((n, p) => n + p.animals.length, 0), 'mood', z.happy, 'fame', z.fame.toFixed(2), 'guests', z.guests.length, 'money', Math.round(z.money), 'last day', z.yesterday);
  for (const { z, log } of good) { assert.equal(z.stars, 5); assert(log[4] >= 20 && log[4] <= 60, 'five stars on day ' + log[4]); }
  for (const { z } of bad) assert(z.stars < 2); assert(idle.z.money >= 3000 && idle.z.stars === 0);

  // a saved zoo comes back the same; a broken one does no harm
  const z = good[0].z, copy = Zoo.load(JSON.parse(JSON.stringify(z.save()))); assert.deepStrictEqual(copy.save(), z.save());
  for (const d of [null, {}, { v: 1, path: 'x', pens: [] }, { ...z.save(), pens: 7 }]) assert.equal(Zoo.load(d), null);
  const odd = Zoo.load({ ...z.save(), money: 'lots', fame: 1 / 0, pens: [[0, 0, 99, 99, 'snow', true, []], [0, 0, 3, 3, 'constructor', true, []], [0, 0, 4, 4, 'snow', true, ['x', 99, -1, 9]], 5] }); assert.equal(odd.pens.length, 1); assert.deepStrictEqual(odd.pens[0].animals.map(a => a.kind), [9]); assert.equal(odd.money, 3500);
  // hunters scare prey, and visitors do not see a pen without a path
  const y = new Zoo(dice(5)); y.money = 1e6; road(y); y.addPen(8, 10, 12, 15, 'savanna'); y.addPen(14, 10, 18, 15, 'savanna'); for (let i = 0; i < 3; i++) y.buy(kind('Zebra'), y.pens[0]); const calm = y.pens[0].moods[2]; y.buy(kind('Lion'), y.pens[1]); assert(y.pens[0].moods[2] < calm); assert.notEqual(y.buy(kind('Lion'), y.pens[0]), '');
  y.addPen(0, 0, 5, 5, 'forest'); y.buy(kind('Red panda'), y.pens[2]); assert(!y.pens[2].open && y.shown.size === 2);
  // a pen grows for the price of the new tiles, keeps its animals and pool, and never runs over a path or another pen
  const g = new Zoo(dice(9)); g.money = 1e5; g.addPen(2, 2, 6, 7, 'savanna'); g.addPen(10, 2, 12, 6, 'snow'); g.layPath(4, 9); const pen = g.pens[0]; g.digPool(pen); for (let i = 0; i < 3; i++) g.buy(kind('Zebra'), pen); const before = g.money, mood = pen.moods[2];
  assert.notEqual(g.growPen(pen, 10, 4), ''); assert.notEqual(g.growPen(pen, 4, 9), ''); assert.notEqual(g.growPen(pen, -1, 4), ''); assert.equal(g.money, before);
  assert.equal(g.growPen(pen, 9, 8), ''); assert.equal(before - g.money, (8 * 7 - 30) * 6); assert(pen.pool && pen.animals.length === 3 && pen.moods[2] > mood); const full = g.money; g.money = 5; assert.equal(g.growPen(pen, 0, 0), 'Not enough money'); g.money = full; assert.deepStrictEqual(Zoo.load(JSON.parse(JSON.stringify(g.save()))).save(), g.save());
  console.log('rules ok');
}
module.exports = { careful, PLAN };
