// Plays the game in phone-sized browsers: node test.js [folder for screenshots]
const assert = require("node:assert"), path = require("node:path");
const { chromium } = require("playwright");
const shots = process.argv[2], url = "file://" + path.join(__dirname, "www/index.html");
let browser;
/** Opens a fresh game, runs one part of the test in it and checks that nothing went wrong on the page. */
async function part(name, play) {
  const context = await browser.newContext({ viewport: { width: 412, height: 892 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }), page = await context.newPage(), errors = [];
  page.on("pageerror", e => errors.push(e.message));
  page.on("console", m => m.type() === "error" && errors.push(m.text()));
  await page.goto(url);
  await play(page, file => shots && page.screenshot({ path: path.join(shots, file + ".png") }));
  assert.deepEqual(errors, [], name);
  await context.close();
  console.log("ok:", name);
}
const fill = (page, n, limit = n) => page.evaluate(async ([n, limit]) => { save.limit = limit; for (let i = 0; i < n; i++) await add(rnd(40, W - 40), rnd(80, H * .95)); }, [n, limit]);
const tap = (page, x, y) => page.evaluate(([x, y]) => land.dispatchEvent(new PointerEvent("pointerdown", { clientX: x, clientY: y })), [x, y]);

const PARTS = {
  async "tapping, sizes and the limit"(page) {
    await page.evaluate(() => Promise.all([...ANIMALS, ...DECOR].flatMap(a => a.forms.map((_, n) => picture(a, n)))));  // every picture exists
    await page.touchscreen.tap(200, 500);
    await page.waitForFunction(() => herd.length === 1);
    assert.equal(await page.evaluate(() => save.found.size), 1, "first tap finds an animal");
    for (const place of ["savanna", "garden"]) {
      const sizes = await page.evaluate(place => { save.place = place; return Promise.all(ANIMALS.filter(a => place === "savanna" || a.places.includes(place)).map(async a => { const [f, g] = [make(a, await picture(a, 0), 0, 0), make(a, await picture(a, 0), 0, 0)]; return [a.length, Math.max(f.w, f.h), Math.max(g.w, g.h)]; })); }, place);
      sizes.sort((a, b) => a[0] - b[0]);
      assert.ok(sizes.every((s, i) => s[1] === s[2] && (!i || s[1] >= sizes[i - 1][1] - 1e-6)), "sizes follow real length");
      assert.ok(sizes[0][1] >= 22 && sizes.at(-1)[1] < 412 * .75, `${place}: drawn ${sizes[0][1]} to ${sizes.at(-1)[1]} px`);
      console.log(`${place}: ${sizes.length} species, drawn ${Math.round(sizes[0][1])} to ${Math.round(sizes.at(-1)[1])} px long`);
    }
    await page.evaluate(() => enter("savanna"));
    await fill(page, 1);
    await page.waitForTimeout(1500);
    await tap(page, ...await page.evaluate(() => [herd[0].x, herd[0].y]));
    assert.ok(await page.evaluate(() => herd.length === 1 && herd[0].dart > 0), "a tapped animal reacts, and nobody new comes");
    await fill(page, 45, 10);
    const here = () => page.evaluate(() => herd.filter(f => !f.leaving).length);
    assert.equal(await here(), 10);
    for (const n of [20, 30, 40, 5]) { await page.tap("#limit"); assert.equal(await page.textContent("#limit span"), String(n)); }
    assert.equal(await here(), 5);
    await page.waitForFunction(() => herd.length === 5, null, { timeout: 8000 });
  },

  async "places"(page, shot) {
    for (const id of await page.evaluate(() => Object.keys(PLACES))) {
      await page.tap("#placeBtn");
      if (id === "savanna") { await page.waitForTimeout(300); await shot("places"); }
      await page.locator("#cards button").nth(await page.evaluate(id => Object.keys(PLACES).indexOf(id), id)).tap();
      assert.ok(await page.evaluate(id => save.place === id && $("places").hidden, id));
      await fill(page, 12);
      await page.waitForFunction(() => plants.length === save.decor[save.place].length);
      assert.ok(await page.evaluate(id => plants.length >= 4 && herd.length >= 12 && herd.every(f => f.a.places.includes(id)), id), `only ${id} animals in ${id}`);
      await page.waitForTimeout(1500);
      // everyone is where it lives: walkers on the ground, swimmers in the water, flyers in the sky
      const lost = await page.evaluate(() => herd.filter(f => !f.leaving && (f.foot < range(f)[0] - 1 || f.foot > range(f)[1] + 1 || f.x < -9 || f.x > W + 9)).map(f => f.a.name));
      assert.deepEqual(lost, [], id);
      assert.ok(await page.evaluate(() => PLACES[save.place].water || !ANIMALS.some(a => a.move === "swim" && a.places.includes(save.place))), `${id} has water for its swimmers`);
      await shot("place-" + id);
    }
  },

  async "planting"(page, shot) {
    await page.waitForFunction(() => plants.length === 6);
    const planted = () => page.evaluate(() => save.decor.savanna.length);
    await tap(page, ...await page.evaluate(() => { const p = plants[0]; return [p.x, p.ground - p.h / 2]; }));
    assert.ok(await page.evaluate(() => plants[0].poke > 0 && save.decor.savanna.length === 6), "a tapped tree reacts and stays");
    await page.tap("#plantBtn");
    await page.locator("#tray button").nth(1).tap();
    await tap(page, 206, 700);
    await page.waitForFunction(() => plants.length === 7);
    assert.equal(await page.evaluate(() => save.decor.savanna[6][0]), await page.getAttribute("#tray button:nth-child(2)", "data-id"));
    await page.waitForTimeout(500);
    await shot("tray");
    await tap(page, ...await page.evaluate(() => { const p = plants.find(p => p.spot === save.decor.savanna[6]); return [p.x, Math.max(p.ground - p.h / 2, H * HORIZON + 2)]; }));
    assert.equal(await planted(), 6, "tapping it again pulls it out");
    await page.evaluate(async () => { for (let i = 0; i < 40; i++) await plantAt(rnd(0, W), rnd(front(0), H)); });
    assert.deepEqual(await page.evaluate(() => [save.decor.savanna.length, plants.length]), [24, 24]);
    assert.deepEqual(await page.evaluate(() => [goBack(), $("tray").hidden]), [true, true]);
    await page.reload();
    assert.equal(await planted(), 24, "plants survive a restart");
  },

  async "movements, reactions and turning the phone"(page, shot) {
    await page.evaluate(async () => {
      enter("river"); save.limit = 40;
      const one = async a => herd.push(make(a, await picture(a, 0), W / 2, H / 2));
      for (const m of Object.keys(SPEED)) await one(ANIMALS.find(a => a.move === m));
      for (const t of ["leap", "spray", "stink", "curl", "shake"]) await one(ANIMALS.find(a => a.tap === t));
      for (const v of Object.keys(VOICES)) if (!ANIMALS.some(a => a.voice === v)) throw new Error("nobody uses voice " + v);
      ac = new AudioContext(); ANIMALS.forEach(speak);  // every voice exists
      herd.forEach(react);
    });
    const inside = () => page.evaluate(() => herd.filter(f => !(f.x > -f.w / 2 && f.x < W + f.w / 2 && f.y > -f.h / 2 && f.y < H + f.h / 2)).map(f => f.a.name));
    await page.waitForTimeout(3000);
    assert.deepEqual(await inside(), []);
    await page.setViewportSize({ width: 892, height: 412 });
    await page.waitForTimeout(2500);
    assert.deepEqual(await inside(), [], "all on screen after turning");
    await shot("wide");
  },

  async "sticker book"(page, shot) {
    await page.evaluate(() => { ANIMALS.filter((a, i) => i % 4 === 0).forEach(a => save.found.add(a.id)); labels(); });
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
    const info = await page.evaluate(() => bigOne.a.info);
    await page.evaluate(() => { save.lang = "en"; tell(bigOne.a); });
    await page.waitForTimeout(400);
    await shot("big");
    for (const lang of ["en", "id"]) { const text = await page.innerText("#card"); for (const t of [info.latin, ...info[lang]]) assert.ok(text.includes(t), `${lang}: ${t}`); if (lang === "en") await page.tap("#lang"); }
    assert.ok(await page.evaluate(() => ANIMALS.every(a => a.info.latin && ["en", "id"].every(l => a.info[l].length === 4 && a.info[l].every(Boolean)))), "every animal has its story in both languages");
    for (const [width, height] of [[412, 892], [892, 412], [360, 640]]) {  // the text never covers the close button
      await page.setViewportSize({ width, height }); await page.waitForTimeout(150);
      const [c, x] = [await page.locator("#card").boundingBox(), await page.locator("#bigClose").boundingBox()];
      assert.ok((c.y >= x.y + x.height || c.x + c.width <= x.x) && c.y >= 0 && c.x >= 0 && c.x + c.width <= width && c.y + c.height <= height, `card fits ${width}x${height}`);
    }
    await page.setViewportSize({ width: 412, height: 892 }); await page.waitForTimeout(150);
    await page.tap("#bigClose");
    assert.deepEqual(await page.evaluate(() => [$("big").hidden, $("book").hidden]), [true, false], "the X goes back to the book");
    assert.deepEqual(await page.evaluate(() => [goBack(), goBack()]), [true, false], "the back button closes one thing at a time");
  },

  async "choosing who comes"(page) {
    await page.evaluate(() => { save.found.add("lion").add("giraffe"); });
    await page.tap("#onlyBtn");
    assert.equal(await page.locator("#grid button:enabled").count(), 2, "only animals she found can be picked");
    for (const n of ["Lion", "Giraffe"]) await page.tap(`#grid [aria-label="${n}"]`);
    await page.tap("#close");
    const come = place => page.evaluate(p => [...new Set(Array.from({ length: 300 }, () => pick(save.found, p).id))].sort(), place);
    assert.deepEqual(await come("savanna"), ["giraffe", "lion"]);
    assert.ok((await come("jungle")).length > 5, "other places keep their own choice");
    await page.reload();
    assert.deepEqual(await come("savanna"), ["giraffe", "lion"], "the choice survives a restart");
    await page.tap("#onlyBtn"); await page.tap("#any"); await page.tap("#close");
    assert.ok((await come("savanna")).length > 5, "the dice brings everyone back");
  },

  async "saves and buttons"(page) {
    const boxes = await Promise.all((await page.locator("#bar button, #tools button").all()).map(b => b.boundingBox()));
    for (const r of boxes) assert.ok(r.width >= 44 && r.height >= 44 && r.x >= 0 && r.x + r.width <= 412, "big enough for small fingers");
    assert.ok(boxes.every((a, i) => boxes.every((b, j) => i === j || a.x + a.width <= b.x || b.x + b.width <= a.x || a.y + a.height <= b.y || b.y + b.height <= a.y)), "no button covers another");
    assert.deepEqual(await page.evaluate(() => { const s = readSave('{"found":["dodo","lion"],"place":"moon","only":{"savanna":["lion","hippopotamus",3],"river":7},"decor":{"savanna":[["rock",0.5,0.5],["rock",9,0],["spruce",0.5,0.5],7,null]}}'); return [[...s.found], s.place, s.only.savanna, s.only.river, s.decor.savanna.length, s.decor.river.length]; }), [["lion"], "savanna", ["lion"], [], 1, 5], "damaged saves");
    assert.deepEqual(await page.evaluate(() => ["{", "null", "7", '{"found":["x",3],"limit":9999,"sound":1}'].map(t => { const s = readSave(t); return [s.found.size, s.limit, s.sound]; })), Array(4).fill([0, 10, true]));
    assert.ok(await page.evaluate(() => Object.entries(PLACES).every(([id, p]) => ANIMALS.some(a => a.name.toLowerCase().replace(/\W+/g, "-") === p.icon) && readSave("{}").decor[id].length === p.start.length)), "icons and starting plants exist and belong");
    const taps = await page.evaluate(() => { let sum = 0; for (let i = 0; i < 40; i++) { const f = new Set(); for (const p of Object.keys(PLACES)) while (ANIMALS.some(a => a.places.includes(p) && !f.has(a.id))) { f.add(pick(f, p).id); sum++; } } return Math.round(sum / 40); });
    console.log(`average taps to fill the book: ${taps}`);
  },
};
(async () => {
  browser = await chromium.launch();
  await Promise.all(Object.entries(PARTS).map(([name, play]) => part(name, play)));
  await part("speed", async page => {  // alone, so that the others do not slow it down
    for (const n of [10, 40]) {
      await fill(page, n);
      await page.waitForTimeout(1500);
      console.log(`fps with ${n} animals:`, await page.evaluate(() => new Promise(ok => { let k = 0, t0; const f = t => { t0 ??= t; if (t - t0 > 2500) ok(Math.round(k / 2.5)); else { k++; requestAnimationFrame(f); } }; requestAnimationFrame(f); })));
    }
  });
  await browser.close();
  console.log("all good");
})().catch(e => { console.error(e); process.exit(1); });
