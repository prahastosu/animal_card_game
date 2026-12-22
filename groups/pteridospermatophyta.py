"""Glossopteris, the tongue-leaved seed fern whose fossils on five continents proved they were once one."""
from _plant import *

tongue = lambda x, y, r, L, w, c: foliage(x, y, r, L, w, c, "spoon", 9, rib="#d9d2c3")
seed = lambda n, x, y: line(f"M{x} {y - 26} V70", 5, "#766d59") + ball(n, x, y, 17, HORN, 22)
ART = f"""{close("#dad5cb", "#ece8e0")}{stalk([(-10, 80), (100, 66), (210, 76), (330, 58), (460, 70)], 15, "#766d59")}{tongue(222, 74, 146, 176, 62, "#8c826c")}{tongue(222, 74, 214, 176, 62, "#8c826c")}{tongue(222, 76, 180, 214, 74, "#a39982")}{tongue(222, 74, 112, 160, 54, "#b7ad9b")}{tongue(222, 74, 248, 160, 54, "#b7ad9b")}{tongue(222, 70, 40, 74, 34, "#8c826c")}{tongue(222, 70, -40, 74, 34, "#8c826c")}{seed("s1", 60, 142)}{seed("s2", 392, 132)}{seed("s3", 424, 160)}{seed("s4", 28, 172)}<circle cx="222" cy="74" r="15" fill="#5f5747"/>"""
save(__file__, ART)
