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
  await page.evaluate(() => Promise.all([...ANIMALS, ...DECOR].flatMap(a => a.forms.map((_, n) => picture(a, n)))));

  await page.touchscreen.tap(200, 400);
  await page.waitForFunction(() => fish.length === 1);
  assert.equal(await page.evaluate(() => save.found.size), 1, "first tap finds an animal");

  // longer animals are drawn longer, the same size every time, and the longest fits the screen
  const sizes = await page.evaluate(() => Promise.all(ANIMALS.map(async a => { const [f, g] = [make(a, await picture(a, 0), 0, 0), make(a, await picture(a, 0), 0, 0)]; return [a.length, Math.max(f.w, f.h), Math.max(g.w, g.h)]; })));
  sizes.sort((a, b) => a[0] - b[0]);
  assert.ok(sizes.every((s, i) => s[1] === s[2] && (!i || s[1] >= sizes[i - 1][1] - 1e-6)), "sizes follow real length");
  console.log(`${sizes.length} species, drawn ${Math.round(sizes[0][1])} to ${Math.round(sizes.at(-1)[1])} px long`);
  assert.ok(sizes.at(-1)[1] < 412 * .75);
  assert.deepEqual(await page.evaluate(() => ANIMALS.filter(a => a.page === "mammal" && a.move === "walk").map(a => a.name)), [], "sea mammals and penguins swim, never walk");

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

  // every place has its own animals, looks and starting decorations, and only animals that live there come
  for (const id of await page.evaluate(() => Object.keys(PLACES))) {
    await page.tap("#placeBtn");
    if (id === "reef") await shot("places");
    await page.locator("#cards button").nth(await page.evaluate(id => Object.keys(PLACES).indexOf(id), id)).tap();
    assert.ok(await page.evaluate(id => save.place === id && $("places").hidden, id));
    await page.evaluate(async () => { save.limit = 20; for (let i = 0; i < 16; i++) await add(rnd(40, W - 40), rnd(80, H * .7)); });
    await page.waitForFunction(() => plants.length === save.decor[save.place].length);
    assert.ok(await page.evaluate(id => plants.length >= 3 && fish.length >= 16 && fish.every(f => f.a.places.includes(id)), id), `only ${id} animals in ${id}`);
    await page.evaluate(() => fish.filter(f => f.a.glow || f.a.taps.length).slice(0, 5).forEach(react));
    await page.waitForTimeout(700);
    await shot("place-" + id);
  }

  // planting: closed tray leaves decorations alone and they react; open tray plants on the sand and pulls out
  await page.evaluate(() => { enter("reef"); });
  await page.waitForFunction(() => plants.length >= 6);
  const tap = (x, y) => page.evaluate(([x, y]) => sea.dispatchEvent(new PointerEvent("pointerdown", { clientX: x, clientY: y })), [x, y]);
  const planted = () => page.evaluate(() => save.decor.reef.length);
  const middle = i => page.evaluate(i => [plants[i].x, plants[i].ground - plants[i].h / 2], i);
  await tap(...await middle(0));
  assert.ok(await page.evaluate(() => plants[0].poke > 0 && save.decor.reef.length === 6), "tapped decoration reacts and stays");
  await page.tap("#plantBtn");
  await page.locator("#tray button").nth(1).tap();
  await tap(206, 860);
  await page.waitForFunction(() => plants.length === 7);
  assert.equal(await page.evaluate(() => save.decor.reef[6][0]), await page.getAttribute("#tray button:nth-child(2)", "data-id"));
  await shot("tray");
  await tap(...await page.evaluate(() => { const p = plants.find(p => p.spot === save.decor.reef[6]); return [p.x, Math.max(p.ground - p.h / 2, sandY(p.x) + 2)]; }));
  assert.equal(await planted(), 6, "tapping it again pulls it out");
  await page.evaluate(async () => { for (let i = 0; i < 40; i++) await plantAt(rnd(0, W), rnd(sandY(0), H)); });
  assert.deepEqual(await page.evaluate(() => [save.decor.reef.length, plants.length]), [24, 24]);
  assert.deepEqual(await page.evaluate(() => [goBack(), $("tray").hidden]), [true, true]);

  // every tap reaction and every movement runs, and leapers come back
  await page.evaluate(async () => { fish.length = 0; for (const m of Object.keys(SPEED)) { const a = ANIMALS.find(a => a.move === m); fish.push(make(a, await picture(a, 0), W / 2, H / 2)); } for (const t of ["leap", "blow", "back", "ink", "puff"]) { const a = ANIMALS.find(a => a.taps.includes(t)); fish.push(make(a, await picture(a, 0), W / 2, H / 2)); } fish.forEach(react); });
  assert.ok(await page.evaluate(() => fish.some(f => f.leap > 0)));
  await page.waitForTimeout(3000);
  assert.ok(await page.evaluate(() => fish.every(f => !f.leap && f.y > 0 && f.y < H && f.x > -20 && f.x < W + 20)), "everyone is back in the sea");

  // book, big animal, and the back button closing one thing at a time
  await page.tap("#bookBtn");
  await page.waitForTimeout(400);
  await shot("book");
  assert.equal(await page.locator("#grid button:enabled").count(), await page.evaluate(() => save.found.size));
  assert.equal(await page.getAttribute("#grid button", "aria-label"), await page.evaluate(() => ANIMALS.find(a => a.id === [...save.found].pop()).name), "newest sticker first");
  const pages = await page.evaluate(() => Object.keys(PAGES).slice(1).map(p => ANIMALS.filter(a => a.page === p).length));
  for (let i = 0; i < pages.length; i++) { await page.locator("#tabs button").nth(i + 1).tap(); assert.equal(await page.locator("#grid button").count(), pages[i]); }
  assert.equal(pages.reduce((a, b) => a + b), await page.evaluate(() => ANIMALS.length), "every animal is on one page");
  await page.locator("#tabs button").first().tap();
  await page.locator("#grid button:enabled").first().click();
  await page.waitForSelector("#big:not([hidden])");
  await page.waitForTimeout(600);
  await shot("big");
  const card = () => page.innerText("#card"), first = await page.evaluate(() => bigFish.a.info);
  for (const lang of ["en", "id"]) { for (const text of [first.latin, ...first[lang]]) assert.ok((await card()).includes(text), `${lang}: ${text}`); if (lang === "en") await page.tap("#lang"); }
  await shot("big-id");
  assert.ok(await page.evaluate(() => ANIMALS.every(a => a.info.latin && ["en", "id"].every(l => a.info[l].length === 4 && a.info[l].every(Boolean)))), "every animal has its story in both languages");
  for (const [width, height] of [[412, 892], [892, 412], [360, 640]]) {  // the text never covers the close button, and the whole of it can be reached
    await page.setViewportSize({ width, height }); await page.waitForTimeout(150);
    const [c, x] = [await page.locator("#card").boundingBox(), await page.locator("#bigClose").boundingBox()];
    assert.ok((c.y >= x.y + x.height || c.x + c.width <= x.x) && c.y >= 0 && c.x >= 0 && c.x + c.width <= width && c.y + c.height <= height, `card fits ${width}x${height}`);
    const cut = await page.evaluate(() => {  // how many animals need a scroll to be read to the end
      const now = bigFish.a, n = ANIMALS.filter(a => { tell(a); return $("card").scrollHeight > $("card").clientHeight; }).length;
      tell(now); return n;
    });
    console.log(`story card ${width}x${height}: ${cut} of ${await page.evaluate(() => ANIMALS.length)} need a scroll`);
    if (width > height) await shot("big-wide");
  }
  await page.setViewportSize({ width: 412, height: 892 }); await page.waitForTimeout(150);
  await page.tap("#bigClose");
  assert.deepEqual(await page.evaluate(() => [$("big").hidden, $("book").hidden]), [true, false], "the X goes back to the book");
  await page.evaluate(a => showBig(ANIMALS.find(b => b.info.latin === a)), first.latin);
  assert.deepEqual(await page.evaluate(() => [goBack(), goBack(), goBack()]), [true, true, false]);

  // choosing: only unlocked animals of this place can be picked, then only they come, here and after a restart
  await page.evaluate(() => { save.found.delete("blue-tang"); save.found.add("ocellaris-clownfish").add("moorish-idol"); });
  await page.tap("#onlyBtn");
  const own = await page.evaluate(() => ANIMALS.filter(a => a.places.includes("reef") && save.found.has(a.id)).length);
  assert.equal(await page.locator("#grid button:enabled").count(), own);
  assert.ok(await page.locator('#grid button:disabled').count() > 0, "locked ones cannot be picked");
  for (const n of ["Ocellaris clownfish", "Moorish idol"]) await page.tap(`#grid [aria-label="${n}"]`);
  await page.tap("#close");
  assert.equal(await page.getAttribute("#onlyBtn", "aria-pressed"), "true");
  await page.waitForFunction(() => fish.every(f => save.only.reef.includes(f.a.id)), null, { timeout: 10000 });  // the others swim away
  await page.evaluate(async () => { for (let i = 0; i < 9; i++) await add(rnd(60, W - 60), rnd(120, H * .7)); });
  await page.waitForTimeout(1500);
  await shot("picked");
  await page.tap("#onlyBtn");
  assert.equal(await page.locator('#grid button:nth-child(-n+2)[aria-pressed=true]').count(), 2, "picked ones come first");
  await page.waitForTimeout(300);
  await shot("pick");
  await page.tap("#close");
  const come = place => page.evaluate(p => [...new Set(Array.from({ length: 300 }, () => pick(save.found, p).id))].sort(), place);
  assert.deepEqual(await come("reef"), ["moorish-idol", "ocellaris-clownfish"]);
  assert.ok((await come("deep")).length > 5, "other places keep their own choice");
  await page.reload();
  assert.deepEqual(await come("reef"), ["moorish-idol", "ocellaris-clownfish"], "the choice survives a restart");
  await page.evaluate(async () => { for (let i = 0; i < 6; i++) await add(200, 300); });
  assert.ok(await page.evaluate(() => fish.length === 6 && fish.every(f => save.only.reef.includes(f.a.id))));
  await page.tap("#onlyBtn"); await page.tap("#any");
  assert.equal(await page.locator('#grid [aria-pressed=true]').count(), 0);
  await page.tap("#close");
  assert.ok((await come("reef")).length > 5, "the dice brings everyone back");
  assert.deepEqual(await page.evaluate(() => readSave('{"found":["blue-tang"],"only":{"reef":["blue-tang","moorish-idol",3],"deep":["blue-tang"],"ice":7}}').only), { reef: ["blue-tang"], farm: [], kelp: [], deep: [], ice: [], ocean: [], mangrove: [], stream: [], forest: [], pond: [] }, "damaged choices");

  // buttons are big enough for small fingers, nothing is wider than the screen
  for (const b of await page.locator("#bar button, #tools button").all()) { const r = await b.boundingBox(); assert.ok(r.width >= 44 && r.height >= 44 && r.x >= 0 && r.x + r.width <= 412); }

  const boxes = await Promise.all((await page.locator("#bar button, #tools button").all()).map(b => b.boundingBox()));
  assert.ok(boxes.every((a, i) => boxes.every((b, j) => i === j || a.x + a.width <= b.x || b.x + b.width <= a.x || a.y + a.height <= b.y || b.y + b.height <= a.y)), "no button covers another");

  // progress survives a restart, and damaged progress does not break the game
  const found = await page.evaluate(() => { store(); return save.found.size; });
  await page.reload();
  assert.equal(await page.evaluate(() => save.found.size), found);
  assert.equal(await planted(), 24, "decorations survive a restart");
  assert.deepEqual(await page.evaluate(() => { const s = readSave('{"found":["giant-clam","blue-tang"],"place":"moon","decor":{"reef":[["rock",0.5,0.5],["rock",9,0],["giant-kelp",0.5,0.5],7,null]}}'); return [[...s.found], s.place, s.decor.reef.length, s.decor.kelp.length]; }), [["blue-tang"], "reef", 1, 6], "older or damaged saves");
  assert.deepEqual(await page.evaluate(() => ["{", "null", "7", '{"found":["x",3],"limit":9999,"sound":1}'].map(t => { const s = readSave(t); return [s.found.size, s.limit, s.sound]; })), Array(4).fill([0, 20, true]));

  const taps = await page.evaluate(() => { let all = []; for (let i = 0; i < 60; i++) { const f = new Set(); let n = 0; for (const p of Object.keys(PLACES)) while (ANIMALS.some(a => a.places.includes(p) && !f.has(a.id))) { f.add(pick(f, p).id); n++; } all.push(n); } return Math.round(all.reduce((s, n) => s + n, 0) / 60); });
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
