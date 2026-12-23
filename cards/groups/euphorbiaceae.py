"""Poinsettia: the red "petals" are leaves; the real flowers are the small yellow cups in the middle."""
from _plant import *

R1, R2, R3 = "#c9203a", "#e0303c", "#f0504c"
cups = "".join(at(x, y, 0, '<circle r="10" fill="#8fae4c"/><path d="M-6 -5 C-6 -13 6 -13 6 -5 C4 0 -4 0 -6 -5Z" fill="#f7d03c"/>' + line("M-4 -10 l-3 -7 M0 -11 v-8 M4 -10 l3 -7", 2.4, "#e0303c")) for x, y in ((0, 0), (17, -10), (-17, -8), (12, 14), (-13, 14), (0, -20)))
ART = f"""{close("#d6e3d3", "#eaf1e8")}{"".join(foliage(224, 166, a, 178, 74, "#3f7a3c" if i % 2 else "#4f8f42", "egg", 5) for i, a in enumerate(range(22, 380, 45)))}{"".join(foliage(224, 166, a, 150, 58, R1, "egg", 5, rib="#f0808a") for a in range(0, 360, 45))}{"".join(foliage(224, 166, a, 114, 48, R2, "egg", 4, rib="#f7a0a0") for a in range(20, 380, 60))}{"".join(foliage(224, 166, a, 72, 34, R3, "egg", 3, rib="#f7b8b0") for a in range(0, 360, 60))}{at(224, 166, 0, cups, 1.05)}"""
save(__file__, ART)
