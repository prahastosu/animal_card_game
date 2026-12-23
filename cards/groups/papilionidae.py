"""Old World swallowtail: tiger stripes, two tails and a false eye to aim at."""
from _bug import *

FORE = "M8 -40 C40 -92 104 -136 158 -140 C172 -138 172 -122 166 -108 C152 -74 134 -46 116 -28 C84 -16 40 -14 10 -18Z"
HIND = "M8 -22 C46 -22 92 -24 114 -14 C126 8 116 34 104 48 C112 66 116 82 108 96 C100 98 96 88 94 74 C92 66 88 62 84 60 C70 74 50 78 38 66 C22 44 12 10 8 -22Z"
half = f'''<path d="{HIND}" fill="#241c1c"/><path d="M16 -14 C48 -16 78 -16 92 -10 C88 10 70 30 48 40 C30 30 20 8 16 -14Z" fill="#f7e07a"/>{line("M46 -14 L44 36 M70 -14 L62 28", 4, "#241c1c")}<g fill="#5f8fd9"><ellipse cx="98" cy="10" rx="6" ry="8"/><ellipse cx="88" cy="28" rx="7" ry="8"/><ellipse cx="72" cy="42" rx="7" ry="7"/></g><g fill="#f7e07a"><circle cx="110" cy="16" r="4.500"/><circle cx="102" cy="36" r="4.500"/><circle cx="86" cy="51" r="4.500"/><circle cx="64" cy="62" r="4.500"/></g><circle cx="42" cy="54" r="9" fill="#e0402c"/><path d="M34 48 q8 -8 16 0" stroke="#5f8fd9" stroke-width="4" fill="none"/>
<path d="{FORE}" fill="#241c1c"/><g fill="#f7e07a"><path d="M52 -26 L64 -54 L82 -62 L84 -28Z M88 -30 L88 -64 L104 -72 L104 -34Z M108 -36 L110 -76 L124 -86 L120 -44Z M124 -52 L130 -90 L142 -100 L136 -68Z M56 -76 L74 -92 L82 -76 L64 -62Z M86 -100 L102 -112 L108 -92 L92 -82Z M116 -118 L134 -126 L134 -110 L118 -100Z M18 -36 L42 -60 L52 -48 L44 -24 L16 -24Z"/><circle cx="154" cy="-118" r="4"/><circle cx="150" cy="-104" r="4"/><circle cx="143" cy="-88" r="0"/></g>{line("M4 -62 C14 -92 26 -112 44 -128", 3.4, "#241c1c")}<ellipse cx="45" cy="-129" rx="6" ry="4" transform="rotate(-40 45 -129)" fill="#241c1c"/>'''
P = [(0, -40, 12), (0, -14, 12), (0, 20, 9), (0, 54, 4)]
ART = f"""{line("M70 333 C80 290 60 250 76 210", 7, "#6f9c45")}{leaf(74, 280, -20, 1)}{"".join(at(76, 200, a, '<path d="M0 0 C12 -16 34 -16 42 0 C34 16 12 16 0 0Z" fill="#b88ad9"/>') for a in range(0, 360, 60))}<circle cx="76" cy="200" r="12" fill="#f7cf4c"/>
{at(246, 190, 16, f'''{flip(half)}{shaded("body", tube(*P), *fur("#f0d45c"), '<path d="M-5 -60 H5 L3 60 H-3Z" fill="#241c1c"/>')}{oval("head", 0, -56, 9, 8, ("#6b5f5c", "#241c1c", "#120e0e"))}''', .95)}"""
save(__file__, ART)
