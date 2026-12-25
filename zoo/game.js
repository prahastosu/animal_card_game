/* The rules of the zoo, without any drawing, so that node can play it too (see test.js). One tile is 2 metres. */
'use strict';
const COLS = 28, ROWS = 21, GATE = [13, ROWS - 1], DAY = 60; // seconds in a day
const LANDS = { savanna: ['Savanna', 6], jungle: ['Jungle', 7], forest: ['Forest', 6], snow: ['Snow', 9] }; // name, price a tile
const PRICE = { path: 5, pool: 250, ticket: 6, grant: 60 };
/** space: tiles for each animal. herd: fewest and most that feel at home. room: metres it needs to the fence. reach: see animals.js. */
const KINDS = [
  { name: 'Elephant', price: 1500, land: 'savanna', space: 30, herd: [2, 5], pool: true, appeal: 10, room: 3, reach: 1.3, with: 'grazers' },
  { name: 'Giraffe', price: 900, land: 'savanna', space: 24, herd: [2, 6], appeal: 8, room: 2.4, reach: 1.15, prey: true, with: 'grazers' },
  { name: 'Zebra', price: 300, land: 'savanna', space: 12, herd: [3, 10], appeal: 4, room: 1.8, reach: .78, prey: true, with: 'grazers' },
  { name: 'Lion', price: 900, land: 'savanna', space: 18, herd: [2, 5], appeal: 9, room: 2.1, reach: .67, hunter: true },
  { name: 'Tiger', price: 1000, land: 'jungle', space: 24, herd: [1, 1], pool: true, appeal: 9, room: 1.8, reach: .6, hunter: true },
  { name: 'Tapir', price: 350, land: 'jungle', space: 12, herd: [1, 3], pool: true, appeal: 4, room: 1.5, reach: .6, prey: true, with: 'forest' },
  { name: 'Komodo dragon', price: 500, land: 'jungle', space: 14, herd: [1, 3], pool: true, appeal: 5, room: 1.9, reach: .5, hunter: true },
  { name: 'Orangutan', price: 900, land: 'jungle', space: 14, herd: [2, 5], appeal: 8, room: 1.2, reach: .42, with: 'forest' },
  { name: 'Polar bear', price: 1200, land: 'snow', space: 28, herd: [1, 2], pool: true, appeal: 9, room: 1.9, reach: .85, hunter: true },
  { name: 'Penguin', price: 250, land: 'snow', space: 5, herd: [5, 14], pool: true, appeal: 5, room: .9, reach: .16, prey: true },
  { name: 'Panda', price: 1600, land: 'forest', space: 18, herd: [1, 2], appeal: 10, room: 1.5, reach: .61, with: 'bamboo' },
  { name: 'Red panda', price: 400, land: 'forest', space: 9, herd: [1, 3], appeal: 5, room: 1.4, reach: .34, with: 'bamboo' },
];
const STARS = [[1, 60], [3, 65], [5, 70], [8, 75], [12, 80]]; // kinds on show, average mood
const SIDES = [[1, 0], [-1, 0], [0, 1], [0, -1]], limit = (v, a, b) => v < a ? a : v > b ? b : v;

class Zoo {
  constructor(random = Math.random) { Object.assign(this, { random, path: new Uint8Array(COLS * ROWS), pens: [], guests: [], money: 3500, day: 1, clock: 0, fame: .5, hungry: false, stars: 0, today: 0, yesterday: 0, news: [], nextGuest: 2, ids: 1 }); this.path[GATE[1] * COLS + GATE[0]] = 1; this.changed(); }
  say(text) { if (this.news.at(-1) !== text) this.news.push(text); }
  pay(n) { this.money -= n; this.today -= n; }

  /* ----- building. Every method gives back '' when done, or the reason why not. ----- */
  static inside(x, z) { return x >= 0 && z >= 0 && x < COLS && z < ROWS; }
  penAt(x, z) { return this.pens.find(p => x >= p.x0 && x <= p.x1 && z >= p.z0 && z <= p.z1); }
  hasPath(x, z) { return Zoo.inside(x, z) && !!this.path[z * COLS + x]; }
  layPath(x, z) {
    if (!Zoo.inside(x, z) || this.path[z * COLS + x]) return 'There is a path already'; if (this.penAt(x, z)) return 'A pen is in the way';
    if (this.money < PRICE.path) return 'Not enough money'; this.money -= PRICE.path; this.path[z * COLS + x] = 1; this.changed(); return '';
  }
  liftPath(x, z) { if (!this.hasPath(x, z)) return 'No path here'; if (x === GATE[0] && z === GATE[1]) return 'The gate has to stay'; this.path[z * COLS + x] = 0; this.money += PRICE.path; this.changed(); return ''; }
  static penCost(x0, z0, x1, z1, land) { return (x1 - x0 + 1) * (z1 - z0 + 1) * LANDS[land][1]; }
  /** `grown` is the pen being made bigger, if any: its own tiles are free and already paid. */
  penProblem(x0, z0, x1, z1, land, grown) {
    if (!Zoo.inside(x0, z0) || !Zoo.inside(x1, z1)) return 'Outside the zoo'; if (x1 - x0 < 2 || z1 - z0 < 2) return 'Make it at least 3 by 3';
    for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) if (this.hasPath(x, z) || (this.penAt(x, z) || grown) !== grown) return 'Something is in the way';
    return this.money < Zoo.penCost(x0, z0, x1, z1, land) - (grown ? Zoo.penCost(grown.x0, grown.z0, grown.x1, grown.z1, land) : 0) ? 'Not enough money' : '';
  }
  /** Stretch a pen until it holds this tile too. Its pool grows along. */
  static stretch(p, x, z) { return [Math.min(p.x0, x), Math.min(p.z0, z), Math.max(p.x1, x), Math.max(p.z1, z)]; }
  growPen(p, x, z) {
    const [x0, z0, x1, z1] = Zoo.stretch(p, x, z), no = this.penProblem(x0, z0, x1, z1, p.land, p); if (no) return no;
    this.money -= Zoo.penCost(x0, z0, x1, z1, p.land) - Zoo.penCost(p.x0, p.z0, p.x1, p.z1, p.land); Object.assign(p, { x0, z0, x1, z1 }); this.changed(); return '';
  }
  addPen(x0, z0, x1, z1, land) { const no = this.penProblem(x0, z0, x1, z1, land); if (no) return no; this.money -= Zoo.penCost(x0, z0, x1, z1, land); this.pens.push({ id: this.ids++, x0, z0, x1, z1, land, pool: false, animals: [] }); this.changed(); return ''; }
  /** What you get back: buildings in full, so that moving things costs nothing; animals at half price. */
  static worth(p) { return Zoo.penCost(p.x0, p.z0, p.x1, p.z1, p.land) + (p.pool ? PRICE.pool : 0) + p.animals.reduce((n, a) => n + KINDS[a.kind].price / 2, 0); }
  removePen(p) { this.money += Zoo.worth(p); this.pens.splice(this.pens.indexOf(p), 1); this.changed(); }
  /** Pool in metres from the pen's corner: middle x, middle z, half width, half depth. */
  static pool(p) { const w = (p.x1 - p.x0 + 1) * 2, d = (p.z1 - p.z0 + 1) * 2, rz = Math.min(3.9, d * .24); return [w / 2, rz + 1.3, Math.min(6.6, w / 2 - 1), rz]; }
  static fits(p, k, pool = p.pool) { const w = (p.x1 - p.x0 + 1) * 2, d = (p.z1 - p.z0 + 1) * 2; return w >= k.room * 2 + 1 && d - (pool ? Zoo.pool(p)[3] * 2 + 1.5 : 0) >= k.room * 2 + .7; }
  static canSwim(p, k) { if (!k.pool || !p.pool) return false; const [, , rx, rz] = Zoo.pool(p); return rx >= k.reach * 3.2 && rz >= k.reach * 2; }
  digPool(p) {
    if (p.pool) return 'It has a pool'; if (p.x1 - p.x0 < 3 || p.z1 - p.z0 < 3) return 'A pool needs a pen of 4 by 4 or more'; if (this.money < PRICE.pool) return 'Not enough money';
    const tight = p.animals.find(a => !Zoo.fits(p, KINDS[a.kind], true)); if (tight) return `No room left for the ${KINDS[tight.kind].name.toLowerCase()}`;
    this.money -= PRICE.pool; p.pool = true; this.changed(); return '';
  }
  buy(kind, p) {
    const k = KINDS[kind]; if (this.money < k.price) return 'Not enough money'; if (!Zoo.fits(p, k)) return `This pen is too small for a ${k.name.toLowerCase()}`;
    const other = p.animals.find(a => a.kind !== kind && !(k.with && k.with === KINDS[a.kind].with)); if (other) return `${k.name} and ${KINDS[other.kind].name.toLowerCase()} cannot live together`;
    if (this.pens.reduce((n, q) => n + q.animals.length, 0) >= 60) return 'The zoo is full: 60 animals';
    this.money -= k.price; p.animals.push({ kind, id: this.ids++ }); this.changed(); return '';
  }
  sell(p, kind) { const i = p.animals.findLastIndex(a => a.kind === kind); if (i < 0) return; p.animals.splice(i, 1); this.money += KINDS[kind].price / 2; this.changed(); }

  /* ----- how the animals feel ----- */
  /** Every need of a kind in a pen: [weight, how well it is met from 0 to 1, what is wrong]. */
  needs(p, kind) {
    const k = KINDS[kind], n = p.animals.filter(a => a.kind === kind).length, tiles = (p.x1 - p.x0 + 1) * (p.z1 - p.z0 + 1), used = p.animals.reduce((s, a) => s + KINDS[a.kind].space, 0);
    const gap = q => Math.max(q.x0 - p.x1, p.x0 - q.x1, q.z0 - p.z1, p.z0 - q.z1) - 1, scary = k.prey && this.pens.find(q => q !== p && gap(q) < 3 && q.animals.some(a => KINDS[a.kind].hunter));
    const list = [[30, p.land === k.land ? 1 : 0, `wants ${LANDS[k.land][0].toLowerCase()} ground`], [30, limit((tiles / used - .35) / .65, 0, 1), 'needs more space'], [20, n < k.herd[0] ? (n - 1) / k.herd[0] : n > k.herd[1] ? .3 : 1, n < k.herd[0] ? `is lonely, wants ${k.herd[0]} or more` : `too many, ${k.herd[1]} at most`]];
    if (k.pool) list.push([20, Zoo.canSwim(p, k) ? 1 : 0, p.pool ? 'needs a bigger pool' : 'wants a pool']); if (k.prey) list.push([25, scary ? 0 : 1, scary ? `is afraid of the ${KINDS[scary.animals[0].kind].name.toLowerCase()} close by` : '']);
    if (this.hungry) list.push([40, 0, 'is hungry: no money for food']); return list;
  }
  mood(p, kind) { const l = this.needs(p, kind); return Math.round(100 * l.reduce((s, [w, v]) => s + w * v, 0) / l.reduce((s, [w]) => s + w, 0)); }
  /** Kinds on show with their best mood: only pens that visitors can reach count. */
  changed() {
    for (const p of this.pens) p.moods = Object.fromEntries([...new Set(p.animals.map(a => a.kind))].map(k => [k, this.mood(p, k)]));
    // steps along the path to each pen and to the gate
    const flood = starts => { const d = new Int16Array(COLS * ROWS).fill(-1), q = starts; for (const i of q) d[i] = 0; for (let h = 0; h < q.length; h++) { const x = q[h] % COLS, z = q[h] / COLS | 0; for (const [a, b] of SIDES) { const i = (z + b) * COLS + x + a; if (this.hasPath(x + a, z + b) && d[i] < 0) { d[i] = d[q[h]] + 1; q.push(i); } } } return d; };
    this.toGate = flood([GATE[1] * COLS + GATE[0]]);
    for (const p of this.pens) { const s = []; for (let x = p.x0; x <= p.x1; x++) for (const z of [p.z0 - 1, p.z1 + 1]) if (this.hasPath(x, z)) s.push(z * COLS + x); for (let z = p.z0; z <= p.z1; z++) for (const x of [p.x0 - 1, p.x1 + 1]) if (this.hasPath(x, z)) s.push(z * COLS + x); p.open = s.some(i => this.toGate[i] >= 0); p.steps = flood(s); }
    const shown = new Map(); let sum = 0, n = 0; for (const p of this.pens) if (p.open) for (const [k, m] of Object.entries(p.moods)) { shown.set(k, Math.max(shown.get(k) || 0, m)); const c = p.animals.filter(a => a.kind === +k).length; sum += m * c; n += c; }
    this.shown = shown; this.happy = n ? Math.round(sum / n) : 0;
    for (const g of this.guests) if (!this.hasPath(g.tx, g.tz)) g.gone = true;
  }
  rate() { let s = 0; while (s < 5 && this.shown.size >= STARS[s][0] && this.happy >= STARS[s][1]) s++; return s; }

  /* ----- time ----- */
  get food() { return Math.round(this.pens.reduce((s, p) => s + p.animals.reduce((n, a) => n + 3 + KINDS[a.kind].price * .018, 0), 0)); }
  step(dt) {
    this.clock += dt; if (this.clock >= DAY) { this.clock -= DAY; this.newDay(); }
    const pull = [...this.shown].reduce((s, [k, m]) => s + KINDS[k].appeal * m / 100, 0), want = this.shown.size ? Math.min(70, (3 + pull * .75) * (.25 + 1.1 * this.fame)) : 0;
    this.nextGuest -= dt; if (this.nextGuest <= 0) { this.nextGuest = 34 / Math.max(2, want); if (this.guests.length < want) this.arrive(); }
    for (const g of this.guests) this.walk(g, dt); if (this.guests.some(g => g.gone)) this.guests = this.guests.filter(g => !g.gone);
  }
  newDay() {
    this.day++; const bill = this.food; this.hungry = this.money < bill; this.pay(Math.min(bill, Math.max(0, this.money))); if (this.hungry) this.say('No money for food. The city helps out, but the animals are hungry.');
    if (this.money < 400) this.pay(-PRICE.grant); this.yesterday = Math.round(this.today); this.today = 0; this.changed();
    const s = this.rate(); if (s > this.stars) this.say(s === 5 ? 'Five stars! Your zoo is the best in the land.' : `Your zoo now has ${s} star${s > 1 ? 's' : ''}!`); else if (s < this.stars) this.say('The zoo lost a star.'); this.stars = s;
  }
  arrive() { const [x, z] = GATE; this.pay(-PRICE.ticket); this.guests.push({ id: this.ids++, x, z, fx: x, fz: z, tx: x, tz: z, part: 1, seen: new Set(), joy: 0, looks: 0, stay: 0, side: this.random() * .6 - .3, pace: .8 + this.random() * .5 }); }
  /** A visitor goes to the closest pen not seen yet, looks, pays for a happy animal, and leaves early after a sad one. */
  walk(g, dt) {
    if (g.stay > 0) { g.stay -= dt; return; }
    if (g.part < 1) { g.part = Math.min(1, g.part + dt * g.pace * .75); g.x = g.fx + (g.tx - g.fx) * g.part; g.z = g.fz + (g.tz - g.fz) * g.part; return; }
    const here = g.tz * COLS + g.tx, pen = g.goal && this.pens.includes(g.goal) && g.goal.animals.length ? g.goal : null;
    if (pen && pen.steps[here] === 0) {
      g.seen.add(pen.id); g.goal = null; g.stay = 3 + this.random() * 3; g.face = [(pen.x0 + pen.x1) / 2, (pen.z0 + pen.z1) / 2];
      for (const [k, m] of Object.entries(pen.moods)) { g.looks++; g.joy += (m - 55) / 45; if (m >= 40) this.pay(-KINDS[k].appeal * m / 100 * .55); if (m < 45) { g.sad = true; if (this.random() < .1) this.say(`Visitors are upset: the ${KINDS[k].name.toLowerCase()} ${this.needs(pen, k).filter(q => q[1] < .7).sort((a, b) => b[0] * (1 - b[1]) - a[0] * (1 - a[1]))[0][2]}.`); } }
      return;
    }
    if (!pen || g.sad) g.goal = g.sad ? null : this.pens.filter(p => p.animals.length && !g.seen.has(p.id) && p.steps[here] >= 0).sort((a, b) => a.steps[here] - b.steps[here])[0];
    const field = g.goal ? g.goal.steps : this.toGate; if (!g.goal && field[here] <= 0) { this.fame += (limit(.45 + .55 * g.joy / Math.max(2, g.looks), 0, 1) - this.fame) * .035; g.gone = true; return; }
    let best = field[here], next = null; for (const [a, b] of SIDES) { const x = g.tx + a, z = g.tz + b; if (this.hasPath(x, z) && field[z * COLS + x] >= 0 && field[z * COLS + x] < best) { best = field[z * COLS + x]; next = [x, z]; } }
    if (!next) { if (g.goal) g.seen.add(g.goal.id); else g.gone = true; g.goal = null; return; }
    g.fx = g.tx; g.fz = g.tz; [g.tx, g.tz] = next; g.part = 0; g.face = null;
  }

  /* ----- saving. What comes back from storage is not trusted. ----- */
  save() { const { money, day, clock, fame, hungry, stars, yesterday, today } = this; return { v: 1, money, day, clock, fame, hungry, stars, yesterday, today, path: this.path.join(''), pens: this.pens.map(p => [p.x0, p.z0, p.x1, p.z1, p.land, p.pool, p.animals.map(a => a.kind)]) }; }
  static load(d, random) {
    const z = new Zoo(random); if (!d || d.v !== 1 || typeof d.path !== 'string' || d.path.length !== COLS * ROWS || !Array.isArray(d.pens)) return null;
    const num = (v, a, b, o) => Number.isFinite(v) ? limit(v, a, b) : o, int = v => Number.isInteger(v) ? v : -1;
    for (let i = 0; i < z.path.length; i++) if (d.path[i] === '1') z.path[i] = 1;
    z.money = 1e9; for (const q of d.pens.slice(0, 80)) { if (!Array.isArray(q) || !Object.hasOwn(LANDS, q[4]) || z.addPen(int(q[0]), int(q[1]), int(q[2]), int(q[3]), q[4])) continue; const p = z.pens.at(-1); if (q[5] === true) z.digPool(p); for (const k of Array.isArray(q[6]) ? q[6].slice(0, 60) : []) if (Object.hasOwn(KINDS, int(k))) z.buy(k, p); }
    return Object.assign(z, { money: num(d.money, 0, 1e8, 3500), day: Math.floor(num(d.day, 1, 1e6, 1)), clock: num(d.clock, 0, DAY, 0), fame: num(d.fame, 0, 1, .5), hungry: d.hungry === true, stars: Math.floor(num(d.stars, 0, 5, 0)), yesterday: num(d.yesterday, -1e8, 1e8, 0), today: num(d.today, -1e8, 1e8, 0) }, z.changed());
  }
}
if (typeof module !== 'undefined') module.exports = { Zoo, KINDS, LANDS, STARS, PRICE, COLS, ROWS, GATE, DAY };
