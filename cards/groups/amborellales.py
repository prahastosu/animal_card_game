"""Amborella of New Caledonia: small cream flowers on the plant whose line split from all other flowers first."""
from _plant import *

TW = [(-10, 280), (110, 226), (224, 180), (330, 110), (430, 30)]
bloom = lambda x, y, s, r=0: at(x, y, r, petals(0, 0, 8, 40, 14, "#fff6e0", 0, "round", edge="#d9c49a") + petals(0, 0, 6, 25, 10, "#fdeec9", 20, "round", edge="#d9c49a") + '<circle r="9" fill="#a8bf5c"/>' + spots([(4 * cos(i * 1.26), 4 * sin(i * 1.26), 1.8) for i in range(5)], "#5f7a2c"), s)
ART = f"""{close("#c6dcd0", "#dfece4")}{sprig(TW, lambda x, y, r, t: foliage(x, y, r, 112, 50, "#4f8f42" if t < .5 else "#5f9c45", "oval", 5, 9), 9, 5, lean=64, alternate=True)}{sprig(TW, lambda x, y, r, t: foliage(x, y, r, 96, 42, "#3f7a3c", "oval", 5, 9), 9, 9, lean=-64, alternate=True)}{stalk(TW, 9, "#7a5a40")}{line("M224 180 L256 226 M212 184 L184 134", 4, "#7a8a4c")}{bloom(142, 206, 1.05)}{bloom(224, 172, 1.4, 10)}{bloom(306, 124, 1.05, 24)}{bloom(258, 232, .75)}{bloom(180, 128, .7)}"""
save(__file__, ART)
