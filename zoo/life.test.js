// The animals without a browser: node zoo/life.test.js. Ten minutes for every pen of a full zoo, six times: planted feet never slide, legs reach them,
// nobody leaves the pen or stands inside a friend for long, swimmers float, and everything else happens on dry land.
const assert = require('assert'), fs = require('fs'), vm = require('vm'), { fork } = require('child_process'), { PLAN } = require('./rules.test.js');
if (process.argv[2] === undefined) {
  const jobs = [0, 1, 2, 3].map(n => new Promise(done => fork(__filename, [n]).on('exit', done)));
  Promise.all(jobs).then(codes => { if (codes.some(Boolean)) process.exit(1); console.log('life ok'); });
} else {
  const read = f => fs.readFileSync(__dirname + '/' + f, 'utf8'); vm.runInThisContext([read('animals.js'), read('game.js').replace(/if \(typeof module.*/, ''), read('scene.js'), 'globalThis.G = { KINDS, MAKERS, Animal, homeOf, boxOf };'].join('\n'));
  const { KINDS, MAKERS, Animal, homeOf, boxOf } = G;
  for (const [name, a, b, c, d, land, pool, count] of PLAN.filter((_, i) => i % 4 === +process.argv[2])) {
    const i = KINDS.findIndex(k => k.name === name), k = MAKERS[i](), p = { x0: a, z0: b, x1: c, z1: d, land, pool: !!pool, animals: [] }, [x0, z0, x1, z1] = boxOf(p), n = Math.max(2, count); let worst = 0;
    for (const start of [44444, 7, 11, 555, 6666, 98765]) {
      let s = start; Math.random = () => (s = s * 16807 % 2147483647) / 2147483647; const all = []; for (let q = 0; q < n; q++) all.push(new Animal(k, homeOf(p, KINDS[i]), all));
      const swims = all[0].canSwim, seen = new Set(); let slide = 0, off = 0, afloat = 0, inside = 0; assert.equal(swims, !!KINDS[i].pool, name);
      for (let t = 0; t < 36000; t++) for (const x of all) {
        const was = x.feet.map(f => [f.sw, ...f.p]); x.step(1 / 60); seen.add(x.now); afloat = Math.max(afloat, x.afloat); assert(!(x.deep > 0 && (x.eat > .1 || x.sleep > .1)), name + ' eats or sleeps in the water'); assert(x.m[0].every(Number.isFinite), name);
        x.feet.forEach((f, j) => { if (!f.sw && !was[j][0]) slide = Math.max(slide, Math.hypot(f.p[0] - was[j][1], f.p[1] - was[j][2])); if (x.eat < .05 && x.sleep < .05) off = Math.max(off, f.stretch / k.reach); });
        for (const [u, v] of [x.out(k.tip[0], 0), x.out(-k.reach * 1.5, 0)]) assert(u > x0 && u < x1 && v > z0 && v < z1, name + ' sticks out of the pen');
        if (all.some(o => o !== x && Math.hypot(x.x - o.x, x.z - o.z) < k.reach * .8)) inside++;
      }
      inside /= 36000 * n; worst = Math.max(worst, off);
      assert.equal(slide, 0, name); assert(off < .12, name + ' foot'); assert(inside < .05, name + ' inside a friend'); assert.equal(seen.size, swims ? 5 : 4, name); assert.equal(afloat > .99, swims, name);
    }
    console.log(`${name} x ${n}: foot at most ${(worst * 100).toFixed(1)}% off its spot`);
  }
}
