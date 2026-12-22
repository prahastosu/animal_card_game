"""Common kingfisher plunging head first after a minnow."""
from _feather import *

BLUE = fur("#1f8fd0")
RUST = "#e8803a"
ART = f"""{swell(244, "#9fd0d8")}
<g transform="translate(212 146) rotate(62) scale(.96)">{feathers(-74, 0, 168, 192, 5, 40, 13, ("#1a6fae", "#2f9fdc"))}
{wing("wf", [(14, -10, 9), (-20, -42, 7), (-54, -54, 5), (-88, -52, 2)], (196, 176), (34, 44), 12, 12, ("#14588c", "#1a6496"), ("#1a6fae", "#1f7abb"), far(BLUE))}
{shaded("body", tube((-78, 0, 9), (-46, 2, 21), (-4, 3, 28), (34, 1, 24)), *BLUE, f'<path d="M-90 12 C-40 8 10 8 70 6 V50 H-90Z" fill="{RUST}"/>')}
{wing("w", [(8, 4, 11), (-26, 30, 9), (-72, 46, 6), (-124, 42, 2)], (164, 184), (36, 48), 13, 13, ("#14588c", "#1a6fae"), ("#2f9fdc", "#4fb4e8"), BLUE)}
{at(54, 0, 0, bill("b", 26, 0, 0, 66, 17, INKS) + shaded("head", "M-32 2 C-32 -24 -8 -32 12 -26 C28 -20 34 -4 28 10 C16 24 -26 26 -32 2Z", *BLUE, f'<path d="M34 -8 C18 -10 0 -4 -14 2 L-18 12 C0 12 18 10 34 6Z" fill="{RUST}"/><path d="M-40 0 H-14 L-20 16 H-40Z M8 12 C16 10 26 10 34 6 V34 H-10Z" fill="#f7f4ee"/>' + spots([(-16, -14, 2.4), (-6, -20, 2.4), (6, -20, 2.4), (-22, -4, 2.2), (-6, -10, 2.2)], "#8fd8f7")) + look(11, -5, 5, "#2a1a14", "#14466c"))}</g>
{fish("f", 330, 298, 14, .9, fur("#c9a03c"))}
<path d="M244 268 C250 234 262 240 266 258 C272 218 288 222 290 254 C300 234 312 244 316 270Z" fill="#e6f5f5" fill-opacity=".85"/>{"".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#e6f5f5"/>' for x, y in ((236, 228), (326, 230), (312, 212)))}{swell(262, "#7fb8c4", 1).replace("/>", ' fill-opacity=".6"/>')}{line("M50 292 h70 M160 312 h60 M370 280 h50", 3, "#d3ecef")}"""
save(__file__, ART)
