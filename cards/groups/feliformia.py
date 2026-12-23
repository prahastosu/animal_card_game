"""Cat branch together: genet on a branch, tiger, hyena and meerkat."""
from _group import *

ART = f"""{outdoors("#f3ecd2", "#dccf9a", "#c9b26a", "#a98f4e")}{line("M196 20 C270 52 360 92 470 136", 14, "#6b4a30")}
{member("viverridae", 318, 94, 76)}{member("hyaenidae", 318, 284, 142)}{member("pantherinae", 142, 306, 148)}{member("herpestidae", 400, 318, 80, flip=True)}"""
save(__file__, ART)
