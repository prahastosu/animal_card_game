// Plays the game in a phone-sized browser: node test.js [folder for screenshots]
const assert = require("node:assert"), path = require("node:path");
const { chromium } = require("playwright");
(async () => {
  const shots = process.argv[2];
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ viewport: { width: 412, height: 892 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true })).newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  page.on("console", m => m.type() === "error" && errors.push(m.text()));
  const shot = name => shots && page.screenshot({ path: path.join(shots, name + ".png") });
  const url = "file://" + path.join(__dirname, "www/index.html");
  const swimming = () => page.evaluate(() => fish.filter(f => !f.leaving).length);
  await page.goto(url);

  // every picture named in animals.js exists
  await page.evaluate(() => Promise.all(ANIMALS.flatMap(a => a.forms.map((_, n) => picture(a, n)))));

  await page.touchscreen.tap(200, 400);
  await page.waitForFunction(() => fish.length === 1);
  assert.equal(await page.evaluate(() => save.found.size), 1, "first tap finds an animal");

  // longer animals are drawn longer, the same size every time, and the longest fits the screen
  const sizes = await page.evaluate(() => Promise.all(ANIMALS.map(async a => { const [f, g] = [make(a, await picture(a, 0), 0, 0), make(a, await picture(a, 0), 0, 0)]; return [a.length, Math.max(f.w, f.h), Math.max(g.w, g.h)]; })));
  sizes.sort((a, b) => a[0] - b[0]);
  assert.ok(sizes.every((s, i) => s[1] === s[2] && (!i || s[1] >= sizes[i - 1][1] - 1e-6)), "sizes follow real length");
  console.log(`${sizes.length} species, drawn ${Math.round(sizes[0][1])} to ${Math.round(sizes.at(-1)[1])} px long`);
  assert.ok(sizes.at(-1)[1] < 412 * .75);

  // tapping an animal makes it react and adds nothing
  await page.waitForTimeout(500);
  await page.evaluate(() => sea.dispatchEvent(new PointerEvent("pointerdown", { clientX: fish[0].x, clientY: fish[0].y })));
  assert.ok(await page.evaluate(() => fish.length === 1 && fish[0].dart > 0), "tapped animal darts");

  // the limit holds, and lowering it sends the extra ones away
  await page.evaluate(async () => { for (let i = 0; i < 45; i++) await add(rnd(40, W - 40), rnd(80, H * .7)); });
  assert.equal(await swimming(), 20);
  await page.waitForTimeout(1800);
  await shot("sea");
  for (const n of [30, 40, 5]) { await page.tap("#limit"); assert.equal(await page.textContent("#limit span"), String(n)); }
  assert.equal(await swimming(), 5);
  await page.waitForFunction(() => fish.length === 5, null, { timeout: 8000 });

  // full sea stays smooth
  await page.evaluate(async () => { save.limit = 40; for (let i = 0; i < 40; i++) await add(rnd(40, W - 40), rnd(80, H * .7)); });
  await page.waitForTimeout(2500);
  const fps = n => page.evaluate(n => { save.limit = n; trim(); return new Promise(ok => { let k = 0, t0; const f = t => { t0 ??= t; if (t - t0 > 2500) ok(Math.round(k / 2.5)); else { k++; requestAnimationFrame(f); } }; setTimeout(() => requestAnimationFrame(f), 2500); }); }, n);
  console.log("fps with 40 animals:", await fps(40), "| with 20:", await fps(20));

  // book, big animal, and the back button closing one thing at a time
  await page.tap("#bookBtn");
  await page.waitForTimeout(400);
  await shot("book");
  assert.equal(await page.locator("#grid button:enabled").count(), await page.evaluate(() => save.found.size));
  await page.locator("#grid button:enabled").first().click();
  await page.waitForSelector("#big:not([hidden])");
  await page.waitForTimeout(600);
  await shot("big");
  assert.deepEqual(await page.evaluate(() => [goBack(), goBack(), goBack()]), [true, true, false]);

  // buttons are big enough for small fingers, nothing is wider than the screen
  for (const b of await page.locator("#bar button").all()) { const r = await b.boundingBox(); assert.ok(r.width >= 44 && r.height >= 44 && r.x >= 0 && r.x + r.width <= 412); }

  // progress survives a restart, and damaged progress does not break the game
  const found = await page.evaluate(() => { store(); return save.found.size; });
  await page.reload();
  assert.equal(await page.evaluate(() => save.found.size), found);
  assert.deepEqual(await page.evaluate(() => ["{", "null", "7", '{"found":["x",3],"limit":9999,"sound":1}'].map(t => { const s = readSave(t); return [s.found.size, s.limit, s.sound]; })), Array(4).fill([0, 20, true]));

  const taps = await page.evaluate(() => { let all = []; for (let i = 0; i < 300; i++) { const f = new Set(); let n = 0; while (f.size < ANIMALS.length) { f.add(pick(f).id); n++; } all.push(n); } return Math.round(all.reduce((s, n) => s + n, 0) / 300); });
  console.log(`average taps to fill the book: ${taps}`);

  // turning the phone keeps every animal on the screen
  await page.evaluate(async () => { for (let i = 0; i < 12; i++) await add(rnd(40, W - 40), rnd(80, H * .7)); });
  await page.setViewportSize({ width: 892, height: 412 });
  await page.waitForTimeout(3000);
  await shot("wide");
  assert.ok(await page.evaluate(() => fish.every(f => f.x > -f.w / 2 && f.x < W + f.w / 2 && f.y > -f.h / 2 && f.y < H + f.h / 2)), "all on screen after turning");
  assert.deepEqual(errors, []);
  await browser.close();
  console.log("all good");
})().catch(e => { console.error(e); process.exit(1); });
