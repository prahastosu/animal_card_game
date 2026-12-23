"""Six kinds of bacteria: hairy rods, spirals, a flower of cells, an orange tower and green rods."""
from _group import *

ART = f"""{lens()}
{member("gammaproteobacteria", 118, 160, 132)}{member("campylobacterota", 321, 160, 132)}
{member("planctomycetota", 62, 322, 103)}{member("myxococcota", 165, 322, 103)}{member("spirochaetota", 272, 322, 103)}{member("chlorobiota", 385, 322, 82)}"""
save(__file__, ART)
