// The animals without a browser: node zoo/life.test.js. Every kind lives in a decorated pen of its own, many minutes and from several starts: planted feet
// never slide, legs reach them, nobody leaves the pen, walks through a tree or stands inside a friend for long, and swimming, playing and climbing all happen.
const assert = require('assert'), fs = require('fs'), vm = require('vm'), { fork } = require('child_process');
if (process.argv[2] === undefined) {
  const jobs = [0, 1, 2, 3].map(n => new Promise(done => fork(__filename, [n]).on('exit', done)));
  Promise.all(jobs).then(codes => { if (codes.some(Boolean)) process.exit(1); console.log('life ok'); });
} else {
  const read = f => fs.readFileSync(__dirname + '/' + f, 'utf8'); vm.runInThisContext([read('animals.js'), read('game.js').replace(/if \(typeof module.*/, ''), 'globalThis.G = { KINDS, MAKERS, Animal, Zoo, THINGS, centre, roll };'].join('\n'));
  const { KINDS, MAKERS, Animal, Zoo, THINGS, centre, roll } = G, dice = s => () => (s = s * 16807 % 2147483647) / 2147483647; let failed = 0;
  for (const [i, K] of KINDS.entries()) if (i % 4 === +process.argv[2]) {
    const k = MAKERS[i](), n = Math.max(2, Math.min(5, K.herd[0])), size = Math.max(6, Math.ceil(Math.sqrt(K.space * n))), zoo = new Zoo(dice(i + 5)); zoo.money = 1e6; zoo.addPen(9, 13, 8 + size, 12 + size, K.land); const p = zoo.pens[0]; for (let q = 0; q < n; q++) zoo.buy(i, p); zoo.decorate(p); for (const type of K.toys) if (!p.things.some(t => t.type === type)) for (const [x, z] of zoo.tiles(p)) if (!zoo.place(type, x, z)) { if (zoo.home(p, i).toys.length > p.things.filter(t => THINGS[t.type].toy).length - 1) break; zoo.clear(x, z); }
    const home = zoo.home(p, i), solid = p.things.filter(t => THINGS[t.type].r && !(K.climbs && t.type === 'frame')).map(t => [...centre(t), THINGS[t.type].r]), [x0, z0, x1, z1] = home.box, seen = new Set(); let slide = 0, off = 0, afloat = 0, inside = 0, out = 0, bump = 0, soggy = 0, top = 0, kicked = 0, still = 0, bad = 0, where = '';
    for (const start of [44444, 7, 555]) {
      Math.random = dice(start); const all = []; for (let q = 0; q < n; q++) all.push(new Animal(k, home, all)); for (const t of p.things) t.ball = null;
      for (let t = 0; t < 36000; t++) { for (const b of p.things) if (b.type === 'ball') { roll(b, home, 1 / 60); if (b.ball && Math.hypot(b.ball.vx, b.ball.vz) > 1) kicked++; }
        for (const x of all) {
          const was = x.feet.map(f => [f.sw, ...f.p]), at = [x.x, x.z]; x.step(1 / 60); seen.add(x.now); afloat = Math.max(afloat, x.afloat); top = Math.max(top, x.rise); if (x.deep > .02 && (x.eat > .1 || x.sleep > .1)) soggy++; if (!x.m.flat().every(Number.isFinite)) bad++;
          x.feet.forEach((f, j) => { if (!f.sw && !was[j][0]) slide = Math.max(slide, Math.hypot(f.p[0] - was[j][1], f.p[1] - was[j][2])); if (x.eat < .05 && x.sleep < .05 && f.stretch / k.reach > off) { off = f.stretch / k.reach; where = `${k.legs[j].n} ${x.now} v${(x.v / k.speed).toFixed(1)} w${(x.w / k.turnRate).toFixed(1)} grip ${x.grip.toFixed(1)}`; } });
          for (const [u, v] of [x.out(k.tip[0], 0), x.out(-k.reach * 1.5, 0)]) if (u < x0 || u > x1 || v < z0 || v > z1) out++;
          if (x.climb === null && solid.some(([a, b, r]) => Math.hypot(a - x.x, b - x.z) < r + K.wide * .4)) bump++; if (all.some(o => o !== x && Math.hypot(x.x - o.x, x.z - o.z) < k.reach * .8)) inside++;
          if (x.now === 'walk' && Math.hypot(x.x - at[0], x.z - at[1]) < 1e-4 && Math.abs(x.w) < .02) still++;
        } }
    }
    const steps = 36000 * n * 3, pct = v => (v / steps * 100).toFixed(1) + '%', wants = ['walk', 'idle', 'eat', 'sleep', 'play', ...(K.swim ? ['swim'] : [])], wrong = [slide && 'feet slide', off > .12 && `foot ${off.toFixed(2)} ${where}`, out / steps > .001 && 'out of the pen ' + pct(out), bump / steps > .005 && 'inside a thing ' + pct(bump), inside / steps > .05 && 'inside a friend ' + pct(inside), soggy && 'eats in water ' + soggy, bad && 'broken pose', still / steps > .04 && 'stuck ' + pct(still), wants.some(w => !seen.has(w)) && 'never does ' + wants.filter(w => !seen.has(w)), K.swim && afloat < .99 && 'does not float', K.climbs && top < 2 && 'does not climb', K.toys.includes('ball') && home.toys.some(t => t.type === 'ball') && !kicked && 'never kicks'].filter(Boolean);
    console.log(`${K.name} x ${n} on ${size} by ${size}: foot ${(off * 100).toFixed(1)}%, friend ${pct(inside)}, thing ${pct(bump)}, out ${pct(out)}${wrong.length ? '  WRONG: ' + wrong.join('; ') : ''}`); failed += wrong.length;
  }
  // small pens, as full as the shop allows, at a slow phone's pace: still one place each, and all inside
  for (const [i, K] of KINDS.entries()) if (i % 4 === +process.argv[2]) for (const size of [3, 4, 5, 7]) {
    Math.random = dice(i * 7 + size); const zoo = new Zoo(dice(3)), k = MAKERS[i](), all = []; zoo.money = 1e7; zoo.addPen(12, 16, 11 + size, 15 + size, K.land); const p = zoo.pens[0], home = zoo.home(p, i), [x0, z0, x1, z1] = home.box; while (p.animals.length < 8 && !zoo.buy(i, p)); for (const _ of p.animals) all.push(new Animal(k, home, all));
    let inside = 0, out = 0; const steps = 1800 * all.length; for (let t = 0; t < 1800; t++) for (const x of all) { x.step(.05); if (!(x.x > x0 && x.x < x1 && x.z > z0 && x.z < z1)) out++; if (all.some(o => o !== x && Math.hypot(x.x - o.x, x.z - o.z) < k.reach * .5)) inside++; }
    if (out || inside > steps * .05) { failed++; console.log(`WRONG: ${all.length} × ${K.name} on ${size} by ${size}: out ${out}, inside a friend ${(inside / steps * 100).toFixed(1)}%`); }
  }
  process.exit(failed ? 1 : 0);
}
