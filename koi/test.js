// Browser check: node koi/test.js [screenshot folder]. Needs playwright.
const assert = require('assert'), { chromium } = require('playwright');
const URL = 'file://' + __dirname + '/index.html', SHOTS = process.argv[2];
const PATS = 'kohaku sanke showa tancho asagi shusui ogon utsuri bekko goshiki ochiba hariwake'.split(' ');
const wait = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  const b = await chromium.launch();
  const run = async ([name, width, height, colorScheme, deviceScaleFactor]) => {
    const pg = await (await b.newContext({ viewport: { width, height }, colorScheme, deviceScaleFactor })).newPage();
    pg.setDefaultTimeout(8000);
    const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    const shot = n => SHOTS && pg.screenshot({ path: `${SHOTS}/${name}-${n}.png` });
    const saved = () => pg.evaluate(() => JSON.parse(localStorage.getItem('koi-pond-v1')).koi);
    // the page saves on pagehide and then on visibilitychange, so write after both
    const store = async v => { await pg.evaluate(v => { const f = () => localStorage.setItem('koi-pond-v1', v); addEventListener('pagehide', f); document.addEventListener('visibilitychange', f); }, v); await pg.reload(); await wait(400); };
    const tool = t => pg.locator('.tool, #foods button', { hasText: t }).first();
    await pg.goto(URL); await wait(500);
    const box = await pg.locator('#view').boundingBox();
    const at = (x, y) => [box.x + box.width * x, box.y + box.height * y];

    // big enough for small fingers, on screen, and never on top of each other
    const checkButtons = async () => assert.deepStrictEqual(await pg.evaluate(() => {
      const all = [...document.querySelectorAll('button')].map(b => [b.innerText, b.getBoundingClientRect(), b.closest('#hud')]).filter(b => b[1].width), hud = all.filter(b => b[2]);
      return [...all.filter(([, r]) => r.width < 44 || r.height < 44), ...hud.filter(([, r]) => r.left < 0 || r.top < 0 || r.right > innerWidth || r.bottom > innerHeight),
        ...hud.filter(([, r], i) => hud.some(([, q], j) => i !== j && r.left < q.right && q.left < r.right && r.top < q.bottom && q.top < r.bottom))].map(b => b[0]);
    }), []);
    await checkButtons();

    // feeding: every food, corners included, gets eaten and the koi grow
    for (const [f, x, y] of [['Pellets', .5, .5], ['Lettuce', .02, .4], ['Watermelon', .98, .4], ['Pellets', .5, .02]]) { await tool(f).click(); await pg.mouse.click(...at(x, y)); }
    await wait(700); await shot('feed'); 
    const want = 10 * .012 + 4 * .018 + 5 * .018; let grown = 0;
    for (let i = 0; i < 40 && want - grown > .005; i++) { await wait(500); grown = ((await pg.evaluate(() => localStorage.getItem('koi-pond-v1'))) ? await saved() : []).reduce((n, k) => n + k.grow, -.5); }
    assert(Math.abs(grown - want) < .005, `food left uneaten: grew ${grown}, wanted ${want}`);

    // make a koi: pattern, paint, undo, repaint, splash, reload
    await pg.click('#make'); await tool('Showa').click(); await tool('Pink').click();
    // the koi lies on the diagonal of the free square, d = -.5 (tail) to .5 (nose)
    const [cx, cy, side] = await pg.evaluate(() => { const h = document.querySelector('#hud').getBoundingClientRect(), t = document.querySelector('#back').getBoundingClientRect().bottom + 4; return [h.width / 2, (t + h.bottom) / 2, Math.min(h.width, h.bottom - t)]; });
    const on = d => [cx + side * d, cy - side * d];
    const rub = async (a, z) => { await pg.mouse.move(...on(a)); await pg.mouse.down(); await pg.mouse.move(...on(z), { steps: 15 }); await pg.mouse.up(); };
    await rub(-.2, .2); await pg.click('#undo'); await rub(-.1, .1);
    await pg.mouse.click(cx - side * .3, cy - side * .3); // misses the koi: must not become a stroke
    await checkButtons();
    await shot('maker'); await pg.click('#go'); await wait(500); await shot('splash');
    await pg.reload(); await wait(400);
    const k = (await saved()).at(-1);
    assert.deepStrictEqual([k.pat, k.strokes.length, k.strokes[0].c], ['showa', 1, 'pink']);

    // edit, then let it go with two taps
    await pg.click('#mine'); await wait(100); await shot('mine'); await tool('Showa').click(); await checkButtons(); await pg.click('#bye'); assert.equal((await saved()).length, 4);
    await pg.click('#bye'); assert.equal((await saved()).length, 3);

    // every new koi starts as a baby; a surprise baby keeps its pattern secret until it has eaten enough
    assert.equal(k.grow, 0);
    await pg.click('#baby'); const baby = (await saved()).at(-1);
    assert(baby.hide && baby.grow === 0 && PATS.includes(baby.pat), JSON.stringify(baby));
    await wait(1500); await shot('baby'); await checkButtons();
    await store(JSON.stringify({ koi: [{ ...baby, pat: 'showa', grow: .19 }] }));
    await pg.click('#mine'); assert.deepStrictEqual(await pg.locator('.tool').allInnerTexts(), ['Baby ?']);
    await tool('Pellets').click(); await pg.mouse.click(...at(.5, .45));
    await pg.locator('.tool', { hasText: 'Showa' }).waitFor({ timeout: 12000 });
    assert.equal((await saved())[0].hide, false); await wait(700); await shot('reveal');

    // net: catch by sweeping, put back unharmed; catch by keyboard, sell with two taps, coins stay after a reload
    const painted = { pat: 'ogon', grow: 1, seed: 5, strokes: [{ c: 'pink', p: [150, 100, 200, 100] }] };
    await store(JSON.stringify({ coins: 'x', koi: [painted] })); assert(!await pg.locator('#coins').isVisible());
    await pg.click('#net'); const tub = pg.locator('#release');
    await pg.mouse.move(...at(.5, .25)); await pg.mouse.down();
    for (let i = 0, x = .9, y; i < 36 && !await tub.isVisible(); i++, x = 1 - x) { y = .15 + i % 12 * .07; await pg.mouse.move(...at(x, y), { steps: 4 }); if (i < 2) await shot('net'); }
    await pg.mouse.up(); await wait(2200); await checkButtons(); await shot('caught');
    await tub.click(); assert.deepStrictEqual((await saved()).map(k => [k.grow, k.strokes]), [[1, painted.strokes]]);
    await pg.focus('#view'); await pg.keyboard.press('Enter');
    await pg.click('#sell'); assert.equal((await saved()).length, 1);
    await pg.click('#sell'); assert.equal((await saved()).length, 0); await wait(300); await shot('sold');
    await pg.reload(); await wait(300); assert.equal(await pg.locator('#coins').innerText(), '10'); await checkButtons();

    // broken saved data must not break the page
    for (const bad of ['{oops', '{"koi":5}', '[]', JSON.stringify({ koi: [null, { pat: '__proto__' }, { pat: 'ogon', body: '<b>', grow: 'x', seed: null, strokes: [{ c: 'red', p: [1] }, { c: 'x', p: [1, 2] }, 7] }] })]) {
      await store(bad); assert(await pg.locator('#foods button').count() === 3, bad);
    }

    assert.deepStrictEqual(errs, []);
    await pg.goto('about:blank');
    // full pond while feeding; the caller measures speed alone, so nothing else competes for the CPU
    return async () => {
    await pg.goto(URL);
    await store(JSON.stringify({ koi: Array.from({ length: 20 }, (_, i) => ({ pat: PATS[i % 12], grow: 1, seed: i, fins: ['short', 'long', 'fan'][i % 3] })) }));
    assert(await pg.locator('#make').isDisabled());
    await tool('Watermelon').click();
    for (let i = 0; i < 8; i++) await pg.mouse.click(...at(.15 + .1 * i, .5));
    await wait(3500); // slow devices get time to lower the sharpness
    for (let i = 0; i < 8; i++) await pg.mouse.click(...at(.15 + .1 * i, .5));
    const fps = await pg.evaluate(() => new Promise(r => { let n = 0; const t = performance.now(); (function f() { n++; performance.now() - t < 2000 ? requestAnimationFrame(f) : r(n / 2); })(); }));
    await shot('full');
    assert(await pg.evaluate(() => document.documentElement.scrollWidth) <= width, 'page wider than the screen');
    assert.deepStrictEqual(errs, []);
    console.log(`${name}: ok, ${fps.toFixed(0)} fps with 20 koi, drawn at ${await pg.evaluate(() => document.querySelector('#view').width / innerWidth)}x`);
    await pg.close();
    assert(fps > 45, 'too slow');
    };
  };
  const speed = await Promise.all([['desk', 1280, 860, 'light', 1], ['mob', 390, 844, 'dark', 2], ['side', 740, 360, 'light', 2], ['tiny', 360, 640, 'light', 2]].map(run));
  for (const f of speed) await f();
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
