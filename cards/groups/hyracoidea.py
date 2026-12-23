"""Rock hyrax on a sunny boulder: guinea-pig shape, no tail, and tusk-like front teeth."""
from _mammal import *

FUR = fur("#a57d52")
BODY = [(128, 196, 30), (160, 180, 46), (212, 176, 47), (258, 170, 38), (286, 156, 28)]
HEAD = "M-34 -14 C-28 -40 2 -46 26 -36 C46 -28 64 -14 68 0 C70 12 62 20 50 20 C32 24 14 32 -10 28 C-32 24 -40 4 -34 -14Z"
ART = f"""{shaded("rock", "M20 350 C30 276 90 236 170 232 C250 226 330 226 384 248 C424 268 440 300 446 350Z", "#dccdb4", "#bda98a", "#94816a", line("M130 262 l34 22 l-8 40 M300 252 l22 30 l-10 44 M220 280 h40", 3, "#9c886d"))}
{paw("hf", [(170, 206), (198, 220), (196, 230)], 15, far(FUR), end=far(fur("#5e4632")))}{paw("af", [(270, 188), (296, 206), (302, 224)], 14, far(FUR), end=far(fur("#5e4632")))}
{trunk("body", BODY, FUR, "#e6cfa6", '<ellipse cx="196" cy="134" rx="14" ry="7" fill="#e9c98f"/>')}
{paw("h", [(142, 202), (174, 216), (156, 234)], 25, FUR, end=fur("#5e4632"))}{paw("a", [(246, 192), (268, 212), (258, 234)], 20, FUR, end=fur("#5e4632"))}
{at(302, 142, 0, ear("e2", 8, -34, 8, 11, 15, FUR, "#6e4f35") + '<path d="M50 18 L58 16 L55 32Z" fill="#fffaf0"/>' + shaded("head", HEAD, *FUR, '<path d="M20 4 C34 -4 56 -4 70 6 V34 H10Z" fill="#e6cfa6"/>') + ear("e", -12, -30, -18, 13, 18, FUR, "#6e4f35") + line("M18 -30 Q30 -34 40 -22", 5, "#e6cfa6") + look(28, -15, 5.600, "#3a2414", "#2c1c10") + nose(66, -6, 6, "#33241a") + line("M62 10 C50 14 40 15 28 13", 2.200, "#6b4a2c") + whiskers(52, 2, 28, "#4a3423"), 1.1)}"""
save(__file__, ART)
