"""Four big hunters."""
from _group import *

ART = f"""{field(173, *GREY)}
{member("allosauridae", 125, 205, 140)}{member("metriacanthosauridae", 334, 205, 140, flip=True)}
{member("carcharodontosauridae", 134, 314, 104)}{member("megaraptora", 338, 314, 104, flip=True)}"""
save(__file__, ART)
