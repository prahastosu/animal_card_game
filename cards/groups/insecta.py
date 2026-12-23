"""Insects together: butterfly, dragonfly, bee, ladybird, grasshopper and ant."""
from _group import *

ART = f"""{close("#dbe8f7", "#eaf2fb")}<path d="M0 300 C120 286 320 292 448 300 V333 H0Z" fill="#8bb765"/>
{member("papilionidae", 100, 142, 126)}{member("odonata", 330, 138, 134)}{member("anthophila", 222, 184, 92)}{member("coccinellidae", 366, 250, 100)}{member("caelifera", 98, 304, 118)}{member("formicidae", 276, 318, 92)}"""
save(__file__, ART)
