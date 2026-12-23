"""Five kinds of bacteria: a green chain, rods, soft cells, spore stalks and a cell of four."""
from _group import *

ART = f"""{lens()}
{member("cyanobacteriota", 184, 140, 81)}{member("bacillota", 400, 140, 81)}
{member("mycoplasmatota", 69, 320, 132)}{member("actinomycetota", 209, 320, 132)}{member("deinococcota", 364, 320, 132)}"""
save(__file__, ART)
