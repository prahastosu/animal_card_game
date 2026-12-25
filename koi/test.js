// Browser check: node koi/test.js [screenshot folder]. Needs playwright.
const assert = require('assert'), { chromium } = require('playwright');
const URL = 'file://' + __dirname + '/index.html', SHOTS = process.argv[2];
const PATS = 'kohaku sanke showa tancho asagi shusui ogon utsuri bekko goshiki ochiba hariwake'.split(' ');
const wait = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  const b = await chromium.launch();
  const run = async ([name, width, height, colorScheme, deviceScaleFactor]) => {
    const pg = await (await b.newContext({ viewport: { width, height }, colorScheme, deviceScaleFactor })).newPage();
    const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    const shot = n => SHOTS && pg.screenshot({ path: `${SHOTS}/${name}-${n}.png` });
    const saved = () => pg.evaluate(() => JSON.parse(localStorage.getItem('koi-pond-v1')).koi);
    // the page saves on pagehide and then on visibilitychange, so write after both
    const store = async v => { await pg.evaluate(v => { const f = () => localStorage.setItem('koi-pond-v1', v); addEventListener('pagehide', f); document.addEventListener('visibilitychange', f); }, v); await pg.reload(); await wait(400); };
    const tool = t => pg.locator('.tool', { hasText: t }).first();
    await pg.goto(URL); await wait(500);
    const press = async t => { await tool(t).click(); await pg.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); };
    const box = await pg.locator('#view').boundingBox();
    const at = (x, y) => [box.x + box.width * x, box.y + box.height * y];

    // feeding: every food, corners included, gets eaten and the koi grow
    for (const [f, x, y] of [['Pellets', .5, .5], ['Lettuce', .03, .03], ['Watermelon', .97, .97], ['Pellets', .5, .02]]) { await press(f); await pg.mouse.click(...at(x, y)); }
    await wait(700); await shot('feed'); 
    const want = 10 * .012 + 4 * .018 + 5 * .018; let grown = 0;
    for (let i = 0; i < 40 && want - grown > .005; i++) { await wait(500); grown = ((await pg.evaluate(() => localStorage.getItem('koi-pond-v1'))) ? await saved() : []).reduce((n, k) => n + k.grow, -.5); }
    assert(Math.abs(grown - want) < .005, `food left uneaten: grew ${grown}, wanted ${want}`);

    // make a koi: pattern, paint, undo, repaint, splash, reload
    await pg.click('#make'); await tool('Showa').click(); await press('Pink');
    const rub = async (a, z) => { await pg.mouse.move(...at(a, 1 - a)); await pg.mouse.down(); await pg.mouse.move(...at(z, 1 - z), { steps: 15 }); await pg.mouse.up(); };
    await rub(.3, .7); await pg.click('#undo'); await rub(.4, .6);
    await pg.mouse.click(...at(.08, .3)); // misses the koi: must not become a stroke
    const small = await pg.evaluate(() => [...document.querySelectorAll('button')].filter(b => { const r = b.getBoundingClientRect(); return r.width && (r.height < 44 || r.width < 44); }).map(b => b.innerText));
    assert.deepStrictEqual(small, []);
    await shot('maker'); await pg.click('#go'); await wait(500); await shot('splash');
    await pg.reload(); await wait(400);
    const k = (await saved()).at(-1);
    assert.deepStrictEqual([k.pat, k.strokes.length, k.strokes[0].c], ['showa', 1, 'pink']);

    // edit, then let it go with two taps
    await tool('Showa').click(); await pg.click('#bye'); assert.equal((await saved()).length, 4);
    await pg.click('#bye'); assert.equal((await saved()).length, 3);

    // broken saved data must not break the page
    for (const bad of ['{oops', '{"koi":5}', '[]', JSON.stringify({ koi: [null, { pat: '__proto__' }, { pat: 'ogon', body: '<b>', grow: 'x', seed: null, strokes: [{ c: 'red', p: [1] }, { c: 'x', p: [1, 2] }, 7] }] })]) {
      await store(bad); assert(await pg.locator('.tool').count() >= 3, bad);
    }

    assert.deepStrictEqual(errs, []);
    await pg.goto('about:blank');
    // full pond while feeding; the caller measures speed alone, so nothing else competes for the CPU
    return async () => {
    await pg.goto(URL);
    await store(JSON.stringify({ koi: Array.from({ length: 20 }, (_, i) => ({ pat: PATS[i % 12], grow: 1, seed: i, fins: ['short', 'long', 'fan'][i % 3] })) }));
    assert(await pg.locator('#make').isDisabled());
    await press('Watermelon');
    for (let i = 0; i < 8; i++) await pg.mouse.click(...at(.15 + .1 * i, .5));
    const fps = await pg.evaluate(() => new Promise(r => { let n = 0; const t = performance.now(); (function f() { n++; performance.now() - t < 2000 ? requestAnimationFrame(f) : r(n / 2); })(); }));
    await shot('full');
    assert(await pg.evaluate(() => document.documentElement.scrollWidth) <= width, 'page wider than the screen');
    assert.deepStrictEqual(errs, []);
    console.log(`${name}: ok, ${fps.toFixed(0)} fps with 20 koi`);
    await pg.close();
    assert(fps > 45, 'too slow');
    };
  };
  const speed = await Promise.all([['desk', 1280, 860, 'light', 1], ['mob', 390, 844, 'dark', 2]].map(run));
  for (const f of speed) await f();
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
