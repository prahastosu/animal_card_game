"""Low whip-tailed Diplodocus and tall Brachiosaurus."""
from _group import *

ART = f"""{field(200, *GREY)}
{member("brachiosauridae", 136, 232, 215)}
{member("diplodocidae", 322, 314, 118, flip=True)}"""
save(__file__, ART)
