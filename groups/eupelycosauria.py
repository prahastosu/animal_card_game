"""Two sail-backs, a gorgonopsian and a living opossum."""
from _group import *

ART = f"""{field(184, *SAVANNA)}
{member("edaphosauridae", 112, 214, 138)}{member("sphenacodontidae", 336, 232, 136, flip=True)}{member("gorgonopsia", 116, 316, 92)}{member("didelphimorphia", 340, 314, 70)}"""
save(__file__, ART)
