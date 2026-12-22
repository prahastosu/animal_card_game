"""Seven-spot ladybird on the trail of aphids."""
from _bug import *

RED = fur("#e0301c")
K = ("#6b6668", "#241e20", "#120e10")
half = legs([[(46, -66), (88, -92), (100, -118)], [(72, -20), (112, -26), (134, -46)], [(66, 40), (102, 66), (116, 94)]], 12, K) + line("M16 -106 L36 -128 L44 -142", 6, "#241e20")
aphid = lambda x, y, r: at(x, y, r, line("M-12 -9 l-7 -7 M-12 9 l-7 7 M0 -10 l0 -9 M0 10 l0 9 M10 -8 l7 -8 M10 8 l7 8", 2.4, "#c9d98c") + '<ellipse rx="17" ry="11" fill="#e0ec9c"/><circle cx="12" cy="-4" r="2" fill="#4f5a1c"/><circle cx="12" cy="4" r="2" fill="#4f5a1c"/>')
ART = f"""{big_leaf("#6faa4c", "#5a9038")}{aphid(396, 60, 130)}{aphid(424, 104, 160)}{aphid(364, 30, 100)}{at(204, 184, 40, f'''{flip(half)}{shaded("body", "M0 -78 C54 -78 82 -36 82 8 C82 58 46 94 0 94 C-46 94 -82 58 -82 8 C-82 -36 -54 -78 0 -78Z", *RED, line("M0 -60 V96", 4, "#8a1c10") + f'<g fill="#241e20"><circle cy="-48" r="18"/><circle cx="-42" cy="-14" r="16"/><circle cx="42" cy="-14" r="16"/><circle cx="-30" cy="44" r="16"/><circle cx="30" cy="44" r="16"/><circle cx="-64" cy="26" r="12"/><circle cx="64" cy="26" r="12"/></g>' + shine("M-62 -20 C-56 -42 -42 -56 -26 -62", 9, .5))}
{shaded("collar", "M-52 -62 C-50 -90 -28 -100 0 -100 C28 -100 50 -90 52 -62 C24 -72 -24 -72 -52 -62Z", *K, '<ellipse cx="-40" cy="-78" rx="11" ry="12" fill="#fff"/><ellipse cx="40" cy="-78" rx="11" ry="12" fill="#fff"/>')}{shaded("head", "M-24 -94 C-22 -114 -10 -118 0 -118 C10 -118 22 -114 24 -94Z", *K, '<circle cx="-10" cy="-104" r="4" fill="#fff"/><circle cx="10" cy="-104" r="4" fill="#fff"/>')}''', .94)}"""
save(__file__, ART)
