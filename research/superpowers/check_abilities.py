"""Every power in superpowers.md has at least 8 abilities in abilities.md, and no ability is listed twice."""
import pathlib, re, collections

here = pathlib.Path(__file__).parent
powers = re.findall(r"^- \*\*(.+?)\*\*:", (here / "superpowers.md").read_text(), re.M)
lines = re.findall(r"^- \*\*(.+?)\*\*: (.+)$", (here / "abilities.md").read_text(), re.M)

assert [p for p, _ in lines] == powers, set(powers) ^ {p for p, _ in lines}
short = [(p, len(a.split(" · "))) for p, a in lines if len(a.split(" · ")) < 8]
assert not short, short
count = collections.Counter(re.sub(r"[^a-z]", "", x.lower()) for _, a in lines for x in a.split(" · "))
assert not [x for x, n in count.items() if n > 1], [x for x, n in count.items() if n > 1]
print(f"{len(lines)} powers, {sum(count.values())} abilities, no repeated names")
