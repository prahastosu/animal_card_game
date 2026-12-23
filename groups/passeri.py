"""Blue jay, bird-of-paradise and tanager on a branch with a goldfinch, robin and starling below."""
from _group import *

ART = f"""{field(206, *FOREST)}{bough("M-10 140 C120 133 300 141 460 134")}
{member("corvidae", 132, 132, 83)}{member("paradisaeidae", 320, 152, 104)}{bough("M-10 234 C120 227 300 235 460 228")}
{member("thraupidae", 146, 226, 62)}{member("fringillidae", 325, 226, 62)}
{member("muscicapoidea", 140, 316, 76)}{member("sturnidae", 317, 316, 76)}"""
save(__file__, ART)
