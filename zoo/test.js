// Browser check: node zoo/test.js [screenshot folder] [phone, desktop or small]. Needs playwright. Plays with a real pointer on three screens.
const assert = require('assert'), { chromium } = require('playwright'), { PLAN } = require('./rules.test.js');
const URL = 'file://' + __dirname + '/index.html', SHOTS = process.argv[2];

(async () => {
  const b = await chromium.launch();
  const open = async (width, height, colorScheme, deviceScaleFactor) => {
    const ctx = await b.newContext({ viewport: { width, height }, colorScheme, deviceScaleFactor }), pg = await ctx.newPage(); pg.errs = []; pg.on('pageerror', e => pg.errs.push(String(e)));
    await pg.goto(URL); await pg.waitForFunction(() => window.ready, null, { timeout: 40000 }); return pg;
  };
  /** The twelve pens of the careful test player, all at once. */
  const fill = pg => pg.evaluate(plan => { const z = new Zoo(); z.money = 1e6; for (let y = 9; y < ROWS; y++) z.layPath(13, y); for (let x = 0; x < 28; x++) z.layPath(x, 9); for (let x = 0; x < 13; x++) z.layPath(x, 16); for (const [n, a, b, c, d, land, pool, count] of plan) { z.addPen(a, b, c, d, land); const p = z.pens.at(-1); if (pool) z.digPool(p); for (let i = 0; i < count; i++) { const no = z.buy(KINDS.findIndex(k => k.name === n), p); if (no) throw Error(n + no); } } z.money = 5000; z.fame = .9; for (let i = 0; i < 600; i++) z.step(.2); begin(z); }, PLAN);

  const play = async ([name, width, height, colorScheme, scale]) => {
    const pg = await open(width, height, colorScheme, scale), shot = n => SHOTS && pg.screenshot({ path: `${SHOTS}/${name}-${n}.png` });
    // every button is big enough, on screen, and nothing lies on top of anything else
    const tidy = async where => assert.deepStrictEqual(await pg.evaluate(() => {
      const box = e => e.getBoundingClientRect(), all = [...document.querySelectorAll('.set, .board, #card, #hint')].filter(e => box(e).width), small = [...document.querySelectorAll('button')].filter(e => { const r = box(e); return r.width && (r.width < 44 || r.height < 44 || e.scrollHeight > e.clientHeight + 1); }).map(e => e.innerText);
      return [...small, ...all.filter(e => { const r = box(e); return r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight || e.scrollWidth > e.clientWidth + 1; }).map(e => 'does not fit: ' + (e.id || e.innerText)), ...all.filter((e, i) => all.some((f, j) => { const r = box(e), q = box(f); return i < j && r.left < q.right && q.left < r.right && r.top < q.bottom && q.top < r.bottom; })).map(e => 'overlap: ' + (e.id || e.innerText))];
    }), [], where);
    const to = (x, z) => pg.evaluate(([x, z]) => { size(); look(); return project([WEST + (x + .5) * TILE, 0, NORTH + (z + .5) * TILE]); }, [x, z]);
    const drag = async (a, b) => { const p = await to(...a), q = await to(...b); await pg.mouse.move(...p); await pg.mouse.down(); await pg.mouse.move((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, { steps: 3 }); await pg.mouse.move(...q, { steps: 3 }); await pg.mouse.up(); };
    const aim = (x, z, s) => pg.evaluate(([x, z, s]) => { cam.to = null; cam.x = WEST + x * TILE; cam.z = NORTH + z * TILE; cam.zoom = cam.z2 = s; }, [x, z, s]);
    await tidy('start'); await shot('start');

    // path, pen, animals, all by hand
    await aim(13, 16, 12); await pg.click('#tools [data-v=path]'); await tidy('path'); await drag([13, 20], [13, 14]); assert.equal(await pg.evaluate(() => zoo.path.reduce((a, b) => a + b)), 7); assert.equal(await pg.evaluate(() => zoo.money), 3470);
    await pg.click('#tools [data-v=pen]'); await tidy('pen'); await drag([14, 15], [19, 20]); await pg.waitForTimeout(700); assert.equal(await pg.evaluate(() => zoo.pens.length && chosen === zoo.pens[0]), true); await tidy('pen card');
    for (let i = 0; i < 3; i++) await pg.click(i ? '[data-v=more2]' : '[data-v=buy2]'); await pg.waitForTimeout(900); await tidy('zebras'); await shot('pen');
    const got = await pg.evaluate(() => [zoo.money, zoo.pens[0].moods[2], bodies.size]); assert(got[0] >= 3470 - 216 - 900 && got[0] < 3470 - 216 - 800); assert.deepStrictEqual(got.slice(1), [100, 3]);
    await pg.click('[data-v=gone]'); assert.equal(await pg.evaluate(() => zoo.pens.length), 1, 'one tap must not remove a pen with animals'); await pg.click('[data-v=close]');
    // a pen may not lie on a path; two fingers move the view and build nothing
    await pg.click('#tools [data-v=pen]'); await drag([10, 15], [15, 18]); assert.equal(await pg.evaluate(() => zoo.pens.length), 1);
    await pg.evaluate(() => { const f = (t, id, x, y) => cv.dispatchEvent(new PointerEvent(t, { pointerId: id, clientX: x, clientY: y, bubbles: true })); cv.setPointerCapture = () => {}; window.was = [cam.x, cam.z]; f('pointerdown', 1, 100, 300); f('pointermove', 1, 130, 320); f('pointerdown', 2, 200, 300); f('pointermove', 1, 150, 360); f('pointermove', 2, 230, 360); f('pointerup', 1, 150, 360); f('pointerup', 2, 230, 360); }); assert(await pg.evaluate(() => zoo.pens.length === 1 && !plan && touch.size === 0 && Math.hypot(cam.x - was[0], cam.z - was[1]) > .3));
    // tapping the pen opens it again, and turning four times comes back
    await pg.click('#tools [data-v=look]'); await aim(16, 17, 12); await pg.mouse.click(...await to(16, 17)); assert.equal(await pg.evaluate(() => chosen === zoo.pens[0]), true); await pg.click('[data-v=close]'); for (let i = 0; i < 4; i++) await pg.click('#right'); assert.equal(await pg.evaluate(() => cam.turn), 4);
    // make the pen bigger by hand: it opens again, and the animals keep living in it
    await pg.click('#tools [data-v=look]'); await aim(16, 17, 12); await pg.mouse.click(...await to(16, 17)); await pg.click('[data-v=grow]'); await tidy('grow'); await aim(16, 17, 12); await drag([18, 16], [21, 15]); assert.deepStrictEqual(await pg.evaluate(() => [zoo.pens[0].x1, chosen === zoo.pens[0], tool, bodies.size, [...bodies.values()].every(a => a.pen.box[2] === boxOf(zoo.pens[0])[2])]), [21, true, 'look', 3, true]); await tidy('grown'); await shot('grown'); await pg.click('[data-v=close]');
    // reload: the zoo is still there
    await pg.evaluate(() => { speed = 0; save(); }); await pg.reload(); await pg.waitForFunction(() => window.ready, null, { timeout: 40000 }); assert.deepStrictEqual(await pg.evaluate(() => [zoo.pens.length, bodies.size, zoo.path.reduce((a, b) => a + b)]), [1, 3, 7]);
    // a full zoo
    await fill(pg); await aim(14, 11, width < 500 ? 9 : 16); await pg.waitForTimeout(1500); await shot('full'); await pg.click('#board'); await tidy('goals'); await shot('goals'); await pg.click('[data-v=close]');
    for (const [n, i] of [['elephants', 11], ['lions', 4]]) { await pg.evaluate(i => { cam.z2 = 26; choose(zoo.pens[i]); }, i); await pg.waitForTimeout(1500); await shot(n); await tidy(n); }
    assert.deepStrictEqual(pg.errs, []); console.log(name, 'ok');
  };

  try { await Promise.all([['phone', 390, 844, 'light', 3], ['desktop', 1280, 800, 'dark', 1], ['small', 360, 640, 'light', 2]].filter(v => !process.argv[3] || v[0] === process.argv[3]).map(play)); } finally { await b.close(); }
})().catch(e => { console.error(e); process.exit(1); });
