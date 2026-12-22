"""Bumblebee coming in to a foxglove-pink bloom, pollen baskets already full."""
from _bug import *

YEL = ("#fff0a0", "#f5c02c", "#c08a1c")
K = ("#6b5f5c", "#2f2624", "#17110d")
BODY = "M74 188 C70 146 112 112 164 114 C206 116 232 140 234 172 C234 208 200 236 154 236 C108 236 78 218 74 188Z"
fluff = line(" ".join(f"M{154 + 80 * cos(radians(a)):.0f} {175 + 60 * sin(radians(a)):.0f} l{10 * cos(radians(a)) - 4:.0f} {9 * sin(radians(a)):.0f}" for a in range(20, 340, 9)), 4, "#2f2624")
petals = "".join(at(388, 214, a, '<path d="M0 0 C18 -26 62 -26 78 0 C62 26 18 26 0 0Z" fill="#e87ab0"/><path d="M12 0 H60" stroke="#c9548c" stroke-width="4" stroke-linecap="round"/>') for a in range(0, 360, 45))
ART = f"""{line("M388 230 C386 270 392 300 384 343", 10, "#5f9c45")}{leaf(388, 300, -150, 1.4)}{petals}<circle cx="388" cy="214" r="22" fill="#f7cf4c"/>{line("M10 120 C30 80 60 90 56 116 C52 140 26 130 36 106 C44 86 66 84 80 92", 3, "#b9c0dc").replace("/>", ' stroke-dasharray="2 10"/>')}
{glass("M206 124 C178 84 128 62 92 70 C84 86 104 108 136 118 C164 128 190 132 204 134Z", "M198 126 C170 100 130 84 98 80", "#e8f0f8", opacity=.8)}{fluff}{shaded("body", BODY, *K, '<path d="M190 90 C214 130 214 210 188 250 L160 250 C182 200 182 140 162 90Z M122 90 C104 140 104 210 122 250 L98 250 C80 200 82 140 100 90Z" fill="#f5c02c"/><path d="M96 90 C114 140 112 210 100 250 H40 V90Z" fill="#fff8ea"/>')}
{oval("chest", 232, 162, 42, 44, YEL, '<ellipse cx="4" cy="-4" rx="20" ry="22" fill="#2f2624"/>')}{glass("M240 126 C222 70 172 26 122 18 C108 32 128 64 160 88 C190 110 220 126 236 134Z", "M234 124 C208 78 168 46 126 32 M206 84 L184 100", "#f3f8fd", opacity=.85)}
{legs([[(214, 200), (200, 236), (170, 252)], [(234, 204), (238, 240), (214, 262)], [(254, 198), (276, 228), (296, 222)]], 11, K)}{oval("pollen", 186, 246, 17, 11, fur("#f0963c"), rot=-24)}
{oval("head", 280, 172, 25, 27, K, '<ellipse cx="6" cy="-14" rx="12" ry="7" fill="#f5c02c"/>')}{facet(290, 170, 7, 13, "#0c0a0a", -8)}{line("M294 152 C314 142 326 148 334 162 M288 148 C304 128 322 128 336 138", 5, "#17110d")}{line("M292 196 C306 206 330 210 362 212", 4.500, "#8f4a2c")}"""
save(__file__, ART)
