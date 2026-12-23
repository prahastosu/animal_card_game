"""Club-tailed Ankylosaurus and a spike-shouldered nodosaur."""
from _group import *

ART = f"""{field(168, *GREY)}
{member("ankylosauridae", 142, 200, 160)}
{member("nodosauridae", 296, 314, 112, flip=True)}"""
save(__file__, ART)
