"""Join the 13 category pages into all.html: one file, one tab per category. Run after the category scripts.

One file, not links, because a page opened from a phone attachment cannot follow links to its neighbours.
"""
import base64, gzip, html, json, pathlib, re, subprocess
from stats import CHARTS

PAGES = "elements forces enhancement transformation life mind senses travel creation soul powers fate umbrella".split()

md = pathlib.Path("../superpowers.md").read_text()
# the line under each category heading is its description
about = dict(re.findall(r"^## (.+?)(?: \(.*\))?\n\n(?![-|])(.+)$", md, re.M))
tabs, packed, titles = "", {}, []
for name in PAGES:
    page = pathlib.Path(name + ".html").read_text()
    heading = re.search(r"<h1>(.*?)</h1>", page)[1]
    color = re.search(r"h2\{margin:6px 0 0;color:(#\w+)", page)[1]
    cards = re.findall(r"<article>.*?</article>", page, re.S)
    titles += [html.unescape(t) for t in re.findall(r"<h2>(.*?)</h2>", page)]
    tabs += f'<button data-t="{name}" style="--c:{color}">{heading} <small>{len(cards)}</small></button>'
    packed[name] = [color, "".join(cards), about[html.unescape(heading)]]

names = re.findall(r"^- \*\*(.+?)\*\*:", md, re.M)
assert sorted(titles) == sorted(names), set(titles) ^ set(names)

style = re.search(r"<style>(.*?)</style>", pathlib.Path("elements.html").read_text(), re.S)[1]
style = re.sub(r"(color:|solid )#(?!f6f1e7|3a3632|17151a)\w+", r"\1var(--c)", style)
style += """
    article{cursor:pointer}article:focus-visible{outline:4px solid var(--c);outline-offset:2px}
    dialog{box-sizing:border-box;width:min(380px,94vw);max-height:92vh;padding:16px;border:2px solid var(--c);border-radius:12px;background:#f6f1e7;color:#17151a;text-align:center}
    dialog::backdrop{background:#000c}dialog h3{margin:0 0 10px;color:var(--c);font:400 18px Georgia,serif;text-transform:uppercase;letter-spacing:.2em}
    #list{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:0;margin:8px 0 12px;list-style:none;font-style:normal;font-size:13px}
    #list li{display:flex}#list span{flex:1;border-radius:8px;padding:8px 6px;border:1px solid var(--c)}
    .radar{width:100%;aspect-ratio:7/4;margin:0;color:var(--c)}#extra,#missing{margin:2px 0;font-style:normal;font-size:13px}#missing{font-weight:bold}#list small{display:block;font-size:10px}
    dl{margin:12px 16px 4px;font-style:normal;font-size:14px;line-height:1.4}dt{color:var(--c);font-size:11px;letter-spacing:.15em;text-transform:uppercase;margin-top:8px}dd{margin:2px 0 0}
    nav{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;width:100%}main{display:contents}
    button{font:13px Georgia,serif;letter-spacing:.06em;padding:10px 14px;border-radius:20px;border:2px solid var(--c);background:#f6f1e7;color:#17151a;cursor:pointer}
    button[aria-pressed=true]{background:var(--c);color:#fff}small{opacity:.7}#hint{width:100%;margin:0;font-size:13px;opacity:.7}#about{width:100%;margin:0;font-size:17px}"""

script = """<script>
const main = document.querySelector('main'), tabs = [...document.querySelectorAll('nav button')];
let pages;
const seen = new IntersectionObserver(es => es.forEach(e => e.target[e.isIntersecting ? 'unpauseAnimations' : 'pauseAnimations']()));
function open_(name) {
  const [color, cards, about] = pages[name];
  document.getElementById('about').textContent = about;
  seen.disconnect();
  main.innerHTML = cards;
  main.querySelectorAll('article').forEach(a => { a.style.setProperty('--c', color); a.tabIndex = 0; });
  main.querySelectorAll('article').forEach(a => {
    const chart = pages.charts[a.querySelector('h2').textContent];
    if (chart) a.append(Object.assign(document.createElement('dl'), { innerHTML: chart.forms.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join('') }));
  });
  main.querySelectorAll('svg').forEach(s => seen.observe(s));
  tabs.forEach(b => b.setAttribute('aria-pressed', b.dataset.t === name));
}
// tapping a card lists its abilities
const box = document.querySelector('dialog'), list = document.getElementById('list');
function show(article) {
  const power = article.querySelector('h2').textContent;
  box.style.setProperty('--c', article.style.getPropertyValue('--c'));
  box.querySelector('h3').textContent = power;
  const chart = pages.charts[power];
  document.getElementById('chart').innerHTML = chart ? chart.radar : '';
  document.getElementById('extra').textContent = chart ? chart.extra : '';
  document.getElementById('missing').textContent = chart ? chart.missing : 'Not charted yet';
  list.replaceChildren(...pages.abilities[power].map((name, i) => {
    const li = document.createElement('li');
    const span = Object.assign(document.createElement('span'), { textContent: name });
    if (chart) span.append(Object.assign(document.createElement('small'), { textContent: chart.tags[i] }));
    li.append(span);
    return li;
  }));
  box.showModal();
}
box.onclick = e => { if (e.target === box || e.target.id === 'close') box.close(); };
main.onclick = e => { const a = e.target.closest('article'); if (a) show(a); };
main.onkeydown = e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('article')) { e.preventDefault(); show(e.target); } };
tabs.forEach(b => b.onclick = () => open_(b.dataset.t));
(async () => {
  const bytes = Uint8Array.from(atob(document.getElementById('data').textContent), c => c.charCodeAt(0));
  pages = await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
  open_(tabs[0].dataset.t);
})().catch(() => main.textContent = 'This browser cannot open the cards. Try an up-to-date Chrome.');
</script>"""

abilities = {p: a.split(" · ") for p, a in re.findall(r"^- \*\*(.+?)\*\*: (.+)$", pathlib.Path("../abilities.md").read_text(), re.M)}
assert list(abilities) == names, "abilities.md and superpowers.md differ"
packed["abilities"] = abilities
packed["charts"] = CHARTS

data = base64.b64encode(gzip.compress(json.dumps(packed).encode(), mtime=0)).decode()

pathlib.Path("all.html").write_text(
    '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    f'<title>Superpowers</title><style>{style}</style><h1>Superpowers · {len(titles)}</h1><p id="hint">Tap a card to see its abilities</p><nav>{tabs}</nav><p id="about" aria-live="polite"></p><main></main><dialog><h3></h3><div id="chart"></div><p id="extra"></p><p id="missing"></p><ul id="list"></ul><button id="close">Close</button></dialog><script id="data" type="text/plain">{data}</script>{script}')

CHECK = """
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 390, height: 800 } });
  const errors = []; page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + process.cwd() + '/all.html');
  await page.waitForSelector('article');
  let total = 0;
  const seenAbout = new Set();
  for (const tab of await page.$$('button[data-t]')) {
    await tab.click();
    await page.waitForTimeout(150);
    seenAbout.add(await page.textContent('#about'));
    total += await page.$$eval('article', a => a.length);
    const paused = await page.$$eval('svg', s => [s[0].animationsPaused(), s[s.length - 1].animationsPaused()]);
    if (!paused[1]) throw new Error('off-screen card still moving');
  }
  for (const tab of await page.$$('button[data-t]')) {
    await tab.click();
    const short = await page.evaluate(() => [...document.querySelectorAll('article')].filter(a => { a.click(); const n = document.querySelectorAll('#list li').length; document.querySelector('dialog').close(); return n < 8; }).length);
    if (short) throw new Error(short + ' cards with under 8 abilities');
  }
  await (await page.$('button[data-t]')).click();
  const forms = await page.$$eval('article dl', d => d.length);
  if (forms !== 15) throw new Error('Basic/Strongest on ' + forms + ' element cards, not 15');
  const wide = await page.evaluate(() => document.documentElement.scrollWidth);
  if (seenAbout.size !== 13 || errors.length || total !== +process.argv[1] || wide > 390) throw new Error([errors, total, wide].join(' '));
  await b.close();
})();
"""
subprocess.run(["node", "-e", CHECK, str(len(titles))], check=True)
print(f"all.html: {len(titles)} cards in {len(PAGES)} tabs ok, {pathlib.Path('all.html').stat().st_size/1e6:.1f} MB")
