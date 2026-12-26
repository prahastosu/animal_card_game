// Browser check: node zoo/test.js [screenshot folder] [phone, desktop, small or sound] [hand or full]. Needs playwright. The parts can run side by side. Plays with a real pointer on three screens.
const assert = require('assert'), { chromium } = require('playwright'), { PLAN } = require('./rules.test.js');
const URL = 'file://' + __dirname + '/index.html', SHOTS = process.argv[2], part = process.argv[4];

(async () => {
  const b = await chromium.launch();
  const open = async (width, height, colorScheme, deviceScaleFactor) => {
    const ctx = await b.newContext({ viewport: { width, height }, colorScheme, deviceScaleFactor }), pg = await ctx.newPage(); pg.errs = []; pg.on('pageerror', e => pg.errs.push(String(e)));
    await pg.goto(URL); await pg.waitForFunction(() => window.ready, null, { timeout: 40000 }); return pg;
  };
  /** The twelve pens of the careful test player, decorated, with workers, all at once. */
  const fill = pg => pg.evaluate(plan => { const z = new Zoo(); z.money = 1e6; for (let y = 21; y < ROWS; y++) z.layPath(21, y); for (let x = 8; x < 36; x++) z.layPath(x, 21); for (let x = 8; x < 21; x++) z.layPath(x, 28); for (const [n, a, b, c, d, land, count] of plan) { z.addPen(a, b, c, d, land); const p = z.pens.at(-1); for (let i = 0; i < count; i++) { const no = z.buy(KINDS.findIndex(k => k.name === n), p); if (no) throw Error(n + no); } z.decorate(p); } for (const j of ['keeper', 'keeper', 'keeper', 'keeper', 'cleaner']) z.hire(j); for (const e of [['bench', 20, 29], ['bench', 22, 29], ['bench', 20, 32], ['food', 22, 30], ['gift', 19, 30], ['lamp', 22, 32], ['flowers', 18, 29], ['flowers', 16, 29], ['lamp', 17, 29]]) { const no = z.addExtra(...e); if (no) throw Error(e + no); } z.money = 5000; z.fame = .9; for (let i = 0; i < 1650; i++) z.step(.2); info = ''; begin(z); }, PLAN);

  const play = async ([name, width, height, colorScheme, scale]) => {
    const pg = await open(width, height, colorScheme, scale), shot = n => SHOTS && pg.screenshot({ path: `${SHOTS}/${name}-${n}.png` });
    // every button is big enough, on screen, and nothing lies on top of anything else
    const tidy = async where => assert.deepStrictEqual(await pg.evaluate(() => {
      const box = e => e.getBoundingClientRect(), all = [...document.querySelectorAll('.set, .board, #card, #hint')].filter(e => box(e).width), small = [...document.querySelectorAll('button')].filter(e => { const r = box(e); return r.width && (r.width < 44 || r.height < 44 || e.scrollHeight > e.clientHeight + 1); }).map(e => e.innerText);
      return [...small, ...all.filter(e => { const r = box(e); return r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight || e.id !== 'sub' && e.scrollWidth > e.clientWidth + 1; }).map(e => 'does not fit: ' + (e.id || e.innerText)), ...all.filter((e, i) => all.some((f, j) => { const r = box(e), q = box(f); return i < j && r.left < q.right && q.left < r.right && r.top < q.bottom && q.top < r.bottom; })).map(e => 'overlap: ' + (e.id || e.innerText))];
    }), [], where);
    const to = (x, z) => pg.evaluate(([x, z]) => { size(); look(); return project([WEST + (x + .5) * TILE, 0, NORTH + (z + .5) * TILE]); }, [x, z]);
    const drag = async (a, b) => { const p = await to(...a), q = await to(...b); await pg.mouse.move(...p); await pg.mouse.down(); await pg.mouse.move((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, { steps: 3 }); await pg.mouse.move(...q, { steps: 3 }); await pg.mouse.up(); };
    const aim = (x, z, s) => pg.evaluate(([x, z, s]) => { cam.to = null; cam.x = WEST + x * TILE; cam.z = NORTH + z * TILE; cam.zoom = cam.z2 = s; }, [x, z, s]);
    if (part !== 'hand') {
    // a full zoo
    await fill(pg); await aim(22, 22, width < 500 ? 9 : 16); await pg.waitForTimeout(1500); await shot('full'); const near = await pg.evaluate(() => heard()); assert(near.crowd > .2 && near.water > 0, JSON.stringify(near)); await pg.click('#board'); await tidy('goals'); await shot('goals'); await pg.click('[data-v=close]');
    for (const [n, i] of [['elephants', 11], ['lions', 4]]) { await pg.evaluate(i => { cam.z2 = 26; choose(zoo.pens[i]); }, i); await pg.waitForTimeout(1500); await shot(n); await tidy(n); }
    await pg.evaluate(() => { chosen = null; use('look'); }); await aim(20, 28, 34); await pg.waitForFunction(() => zoo.guests.some(g => g.sat) && zoo.sold > 0, null, { timeout: 30000 }); await pg.evaluate(() => { for (const g of zoo.guests) if (g.id % 6 === 0) g.gift = 'bought'; }); await pg.waitForTimeout(300); await shot('shops'); await pg.click('#board'); await tidy('shops card');
    }
    if (part === 'full') { assert.deepStrictEqual(pg.errs, []); console.log(name, 'full ok'); await pg.context().close(); return; }
    if (part !== 'hand') { await pg.evaluate(() => { begin(new Zoo()); use('look'); info = 'new'; card(); }); }
    // choose the land: a medium grassland without water, after a look at another one
    await tidy('choose'); await shot('choose'); await pg.click('[data-v=sizesmall]'); await pg.click('[data-v=terrainsnow]'); await pg.click('[data-v=waterriver]'); await pg.click('[data-v=start]'); assert.deepStrictEqual(await pg.evaluate(() => [zoo.area.x1 - zoo.area.x0 + 1, zoo.terrain, zoo.wild.some(Boolean), $('card').hidden]), [20, 'snow', true, true]); await pg.waitForTimeout(500); await shot('river');
    const again = async () => { await pg.click('#board'); await tidy('zoo'); await pg.click('[data-v=new]'); await pg.click('[data-v=new]'); }; await again(); await pg.click('[data-v=sizemedium]'); await pg.click('[data-v=terraingrass]'); await pg.click('[data-v=waternone]'); await pg.click('[data-v=start]'); await tidy('start'); await shot('start');

    // path, pen, animals, all by hand
    const zebra = await pg.evaluate(() => KINDS.findIndex(k => k.name === 'Zebra')), mood = () => pg.evaluate(k => zoo.mood(zoo.pens[0], k), zebra); await pg.evaluate(() => speed = 0);
    await aim(21, 28, 12); await pg.click('#tools [data-v=path]'); await tidy('path'); await drag([21, 32], [21, 26]); assert.equal(await pg.evaluate(() => zoo.path.reduce((a, b) => a + b)), 7); assert.equal(await pg.evaluate(() => zoo.money), 4170);
    await pg.click('#tools [data-v=pen]'); await tidy('pen'); await drag([22, 27], [27, 32]); await pg.waitForTimeout(700); assert.equal(await pg.evaluate(() => zoo.pens.length && chosen === zoo.pens[0]), true); await tidy('pen card');
    const owned = () => pg.evaluate(() => [zoo.pens[0].animals.length, zoo.money]), purse = (await owned())[1]; await pg.click(`[data-v=buy${zebra}]`); await tidy('offer'); await shot('offer'); assert.deepStrictEqual(await owned(), [0, purse], 'one tap must not buy'); assert.deepStrictEqual(await pg.evaluate(() => [goBack(), !!offer, !!chosen]), [true, false, true], 'Back closes the offer, not the pen'); await pg.click(`[data-v=buy${zebra}]`); await pg.click('[data-v=back]'); await pg.click(`[data-v=buy${zebra}]`);
    while (await pg.evaluate(() => offer.n) > 2) await pg.click('[data-v=less]'); while (await pg.evaluate(() => offer.n) < 2) await pg.click('[data-v=plus]'); await pg.click('[data-v=buy]'); assert.equal((await owned())[0], 2); await pg.click(`[data-v=more${zebra}]`); await pg.click('[data-v=buy]'); await pg.click(`[data-v=sell${zebra}]`); assert.equal((await owned())[0], 3, 'one tap must not sell'); await pg.waitForTimeout(900); await tidy('zebras'); await shot('pen'); assert.equal(await pg.evaluate(() => bodies.size), 3);
    // decorate: water follows the finger, a ball by one tap, Remove, and the rest by itself
    const bare = await mood(); await pg.click('[data-v=deco]'); await aim(25, 30, 12); await tidy('decorate'); await drag([24, 31], [26, 31]); assert.equal(await pg.evaluate(() => zoo.soil.filter(v => v === 1).length), 3);
    await pg.click('#sub button:has-text("Ball")'); await pg.mouse.click(...await to(24, 28)); await pg.click('#sub button:has-text("Rock")'); await pg.mouse.click(...await to(26, 28)); assert.deepStrictEqual(await pg.evaluate(() => zoo.pens[0].things.map(t => t.type)), ['ball', 'rock']); await pg.click('#sub2 button:has-text("Remove")'); await pg.mouse.click(...await to(26, 28)); assert.equal(await pg.evaluate(() => zoo.pens[0].things.length), 1);
    await shot('decorate'); await pg.click('#sub2 button:has-text("Do it for me")'); await tidy('decorated'); const nice = await mood(); assert(nice >= 95 && bare < nice, `mood ${bare} then ${nice}`); await pg.click('#sub2 button:has-text("Done")'); await pg.waitForTimeout(700); await shot('decorated');
    await pg.click('[data-v=gone]'); assert.equal(await pg.evaluate(() => zoo.pens.length), 1, 'one tap must not remove a pen with animals'); await pg.click('[data-v=close]');
    // a keeper walks into the pen, feeds and cleans; land can be bought
    await pg.click('#board'); await pg.click('[data-v=hirekeeper]'); await pg.click('[data-v=landnorth]'); await tidy('workers'); await shot('zoo'); assert.deepStrictEqual(await pg.evaluate(() => [zoo.staff.length, zoo.bought]), [1, 1]); await pg.click('[data-v=close]');
    await pg.evaluate(() => { zoo.pens[0].food = .2; speed = 1; }); await pg.waitForFunction(() => zoo.staff.some(w => zoo.penAt(Math.floor((w.x - WEST) / TILE), Math.floor((w.z - NORTH) / TILE))), null, { timeout: 40000 }); await aim(24, 29, 24); await pg.waitForTimeout(500); await shot('keeper'); await pg.waitForFunction(() => zoo.pens[0].food > .8, null, { timeout: 40000 }); await pg.evaluate(() => speed = 0); await aim(21, 28, 12);
    // a pen may not lie on a path; two fingers move the view and build nothing
    await pg.click('#tools [data-v=pen]'); await drag([18, 27], [23, 30]); assert.equal(await pg.evaluate(() => zoo.pens.length), 1);
    await pg.evaluate(() => { const f = (t, id, x, y) => cv.dispatchEvent(new PointerEvent(t, { pointerId: id, clientX: x, clientY: y, bubbles: true })); cv.setPointerCapture = () => {}; window.was = [cam.x, cam.z]; f('pointerdown', 1, 100, 300); f('pointermove', 1, 130, 320); f('pointerdown', 2, 200, 300); f('pointermove', 1, 150, 360); f('pointermove', 2, 230, 360); f('pointerup', 1, 150, 360); f('pointerup', 2, 230, 360); }); assert(await pg.evaluate(() => zoo.pens.length === 1 && !plan && touch.size === 0 && Math.hypot(cam.x - was[0], cam.z - was[1]) > .3));
    // tapping the pen opens it again, and turning four times comes back
    await pg.click('#tools [data-v=look]'); await aim(24, 29, 12); await pg.mouse.click(...await to(24, 29)); assert.equal(await pg.evaluate(() => chosen === zoo.pens[0]), true); await pg.click('[data-v=close]'); for (let i = 0; i < 4; i++) await pg.click('#right'); assert.equal(await pg.evaluate(() => cam.turn), 4);
    // make the pen bigger by hand: it opens again, and the animals keep living in it
    await pg.click('#tools [data-v=look]'); await aim(24, 29, 12); await pg.mouse.click(...await to(24, 29)); await pg.click('[data-v=grow]'); await tidy('grow'); await aim(24, 29, 12); await drag([26, 28], [29, 27]); assert.deepStrictEqual(await pg.evaluate(() => [zoo.pens[0].x1, chosen === zoo.pens[0], tool, bodies.size, [...bodies.values()].every(a => a.pen.box[2] === boxOf(zoo.pens[0])[2])]), [29, true, 'look', 3, true]); await tidy('grown'); await shot('grown'); await pg.click('[data-v=close]');
    await pg.click('#board'); assert.deepStrictEqual(await pg.evaluate(() => [goBack(), $('card').hidden, goBack()]), [true, true, false]);
    // reload: the zoo is still there
    const had = await pg.evaluate(() => { speed = 0; save(); return JSON.stringify(zoo.pens[0].things.map(t => [t.type, t.x, t.z])); }); await pg.reload(); await pg.waitForFunction(() => window.ready, null, { timeout: 40000 }); assert.deepStrictEqual(await pg.evaluate(() => [zoo.pens.length, bodies.size, zoo.path.reduce((a, b) => a + b), zoo.staff.length, JSON.stringify(zoo.pens[0].things.map(t => [t.type, t.x, t.z])), $('card').hidden]), [1, 3, 7, 1, had, true]);
    // sound: starts by itself after a touch, stops with the button, and the choice is remembered
    const plays = () => pg.waitForTimeout(400).then(() => pg.evaluate(() => ambience?.ctx.state)); await pg.click('[data-v=look]'); assert.equal(await plays(), 'running'); await pg.click('#sound'); assert.equal(await plays(), 'suspended'); await pg.click('[data-v=look]'); assert.equal(await plays(), 'suspended');
    await pg.reload(); await pg.waitForFunction(() => window.ready, null, { timeout: 40000 }); await pg.click('[data-v=look]'); assert.deepStrictEqual([await plays(), await pg.getAttribute('#sound', 'aria-pressed')], [undefined, 'false']); await pg.click('#sound'); assert.equal(await plays(), 'running');
    // extras: a bench and a food shop beside the path by tapping, flowers by dragging, Remove
    await pg.click('#tools [data-v=extra]'); await aim(20, 29, 12); await tidy('extras'); await pg.click('#sub button:has-text("Bench")'); await pg.mouse.click(...await to(18, 29)); assert.equal(await pg.evaluate(() => zoo.extras.length), 0, 'a bench needs a path'); await pg.mouse.click(...await to(20, 27)); await pg.evaluate(() => zoo.money = 3000); await pg.click('#sub button:has-text("Food")'); await pg.mouse.click(...await to(20, 30)); await pg.click('#sub button:has-text("Flowers")'); await drag([19, 26], [15, 26]);
    assert.deepStrictEqual(await pg.evaluate(() => zoo.extras.map(e => [e.type, e.x, e.z])), [['bench', 20, 27], ['food', 19, 30], ['flowers', 19, 26], ['flowers', 17, 26], ['flowers', 15, 26]]); await pg.click('#sub button:has-text("Remove")'); await pg.mouse.click(...await to(15, 26)); assert.equal(await pg.evaluate(() => zoo.extras.length), 4); await pg.waitForTimeout(400); await shot('extras'); await pg.click('#tools [data-v=look]');
    assert.deepStrictEqual(pg.errs, []); console.log(name, 'ok');
  };

  /** Listen to a few seconds of every kind of land: never silent, never too loud, and visitors and water can be heard. */
  const listen = async () => {
    const pg = await b.newPage(); await pg.goto(URL); const level = o => pg.evaluate(async o => { const c = new OfflineAudioContext(2, 44100 * 10, 44100), a = new Ambience(c); a.update(o, 10); const d = (await c.startRendering()).getChannelData(0).subarray(44100 * 4); let sum = 0, top = 0; for (const v of d) { sum += v * v; top = Math.max(top, Math.abs(v)); } return [Math.sqrt(sum / d.length), top]; }, o);
    for (const terrain of ['grass', 'desert', 'jungle', 'snow']) { const [quiet, crowd, all] = await Promise.all([[0, 0], [1, 0], [1, 1]].map(([crowd, water]) => level({ terrain, crowd, water }))); console.log(terrain, [quiet, crowd, all].flat().map(v => v.toFixed(3)).join(' ')); assert(quiet[0] > .002 && crowd[0] > quiet[0] * 1.15 && all[0] > crowd[0] && all[1] < .8, terrain); }
    await pg.close();
  };

  try { if (!process.argv[3] || process.argv[3] === 'sound') await listen(); await Promise.all([['phone', 390, 844, 'light', 3], ['desktop', 1280, 800, 'dark', 1], ['small', 360, 640, 'light', 2]].filter(v => !process.argv[3] || v[0] === process.argv[3]).map(play)); } finally { await b.close(); }
})().catch(e => { console.error(e); process.exit(1); });
