// Browser check: node zoo/test.js [screenshot folder]. Needs playwright.
const assert = require('assert'), { chromium } = require('playwright');
const URL = 'file://' + __dirname + '/index.html', SHOTS = process.argv[2];

(async () => {
  const b = await chromium.launch();
  const run = async ([name, width, height, colorScheme, deviceScaleFactor]) => {
    const pg = await (await b.newContext({ viewport: { width, height }, colorScheme, deviceScaleFactor })).newPage();
    const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    const shot = n => SHOTS && pg.screenshot({ path: `${SHOTS}/${name}-${n}.png` });
    await pg.goto(URL); await pg.waitForFunction(() => window.zoo, null, { timeout: 40000 }); await pg.waitForTimeout(600);

    // buttons: big enough, on screen, not on top of each other
    assert.deepStrictEqual(await pg.evaluate(() => {
      const all = [...document.querySelectorAll('.set, .board')].map(e => e.getBoundingClientRect()), small = [...document.querySelectorAll('button')].filter(e => { const r = e.getBoundingClientRect(); return r.width < 44 || r.height < 44; }).map(e => e.innerText);
      return [...small, ...all.filter(r => r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight).map(() => 'off screen'), ...all.filter((r, i) => all.some((q, j) => i !== j && r.left < q.right && q.left < r.right && r.top < q.bottom && q.top < r.bottom)).map(() => 'overlap')];
    }), []); await shot('elephant');

    // four turns come back to the start, zoom changes, dragging moves the ground with the finger
    for (let i = 0; i < 4; i++) await pg.click('#right');
    await pg.click('#in'); await pg.waitForTimeout(900);
    const cam = () => pg.evaluate(() => ({ ...zoo.cam })), c0 = await cam(); assert.equal(c0.turn, 4); assert(c0.z2 > 58);
    await pg.mouse.move(width / 2, height / 2); await pg.mouse.down(); await pg.mouse.move(width / 2 + 60, height / 2 + 20, { steps: 4 }); await pg.mouse.up();
    const c1 = await cam(); assert(c1.follow === -1 && Math.hypot(c1.x - c0.x, c1.z - c0.z) > .3, 'drag did not move the view');
    for (const n of ['Komodo', 'Penguin', 'Red panda']) { await pg.click(`#who button:has-text("${n}")`); await pg.waitForTimeout(1500); assert.equal((await pg.textContent('#who [aria-pressed=true]')).trim(), n); await shot(n.toLowerCase()); }
    assert(await pg.isDisabled('#act [data-v=swim]'), 'a red panda should not swim'); await pg.click('#who button:has-text("Tiger")'); await pg.click('#act [data-v=swim]'); await pg.waitForTimeout(400); assert.equal(await pg.textContent('#status'), 'Swimming');
    await pg.click('#crowd'); await pg.waitForTimeout(1500); await shot('crowd'); assert.equal(await pg.evaluate(() => zoo.animals.length), 40); await pg.click('#crowd'); assert.equal(await pg.evaluate(() => zoo.animals.length), 12);
    if (name !== 'desktop') { assert.deepStrictEqual(errs, []); return console.log(name, 'ok'); }

    // ten minutes of zoo life per animal: planted feet never slide, legs reach them, nobody leaves the pen,
    // swimmers float, and everything else happens on dry land
    const life = await pg.evaluate(() => zoo.animals.map(({ k, pen }) => {
      let seed = 1; Math.random = () => (seed = seed * 16807 % 2147483647) / 2147483647; const a = new zoo.Animal(k, pen); // the same walk every run
      const o = { n: a.k.name, slide: 0, stretch: 0, out: 0, bad: 0, afloat: 0, soggy: 0, swims: a.canSwim, seen: {} }; a.set('auto'); const t0 = performance.now();
      for (let i = 0; i < 36000; i++) {
        const was = a.feet.map(f => [f.sw, ...f.p]); a.step(1 / 60); o.seen[a.now] = 1;
        a.feet.forEach((f, k) => { if (!f.sw && !was[k][0]) o.slide = Math.max(o.slide, Math.hypot(f.p[0] - was[k][1], f.p[1] - was[k][2])); o.afloat = Math.max(o.afloat, a.afloat); if (a.deep > 0 && (a.eat > .1 || a.sleep > .1)) o.soggy++; if (a.eat < .05 && a.sleep < .05) o.stretch = Math.max(o.stretch, f.stretch / a.k.reach); });
        const [x0, z0, x1, z1] = a.pen.box, nose = a.out(a.k.tip[0], 0), rear = a.out(-a.k.reach * 1.5, 0);
        for (const [x, z] of [nose, rear]) if (x < x0 || x > x1 || z < z0 || z > z1) o.out++;
        if (!a.m.flat().every(Number.isFinite)) o.bad++;
      } o.ms = (performance.now() - t0) / 36000; return o;
    }));
    for (const o of life) { assert.equal(o.slide, 0, o.n); assert.equal(o.out, 0, o.n + ' left the pen'); assert.equal(o.bad, 0); assert(o.stretch < .12, `${o.n}: foot pulled off its place by ${o.stretch}`); assert.equal(Object.keys(o.seen).length, o.swims ? 5 : 4, o.n); assert.equal(o.soggy, 0); assert.equal(o.afloat > .99, o.swims, o.n + ' in water'); }
    assert.deepStrictEqual(errs, []);
    console.log(name, 'ok:', life.map(o => `${o.n} ${(o.stretch * 100).toFixed(1)}%`).join(', '), '= worst distance of a foot from its spot;', (life.reduce((n, o) => n + o.ms, 0) / 12).toFixed(3), 'ms a step');
  };
  try { await Promise.all([['phone', 390, 844, 'light', 3], ['desktop', 1280, 800, 'dark', 1], ['small', 360, 640, 'light', 2]].map(run)); } finally { await b.close(); }
})().catch(e => { console.error(e); process.exit(1); });
