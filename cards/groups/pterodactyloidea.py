"""Tall azhdarchid, comb-toothed wader and crested glider."""
from _group import *

ART = f"""{field(206, *GREY)}
{member("ornithocheiroidea", 224, 120, 100)}
{member("azhdarchoidea", 129, 312, 180)}{member("ctenochasmatoidea", 342, 312, 135, flip=True)}"""
save(__file__, ART)
