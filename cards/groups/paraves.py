"""Archaeopteryx gliding, a raptor running, a sleeping troodontid and a living gull."""
from _group import *

ART = f"""{field(168, *SAVANNA)}
{member("basal-avialae", 124, 138, 126)}
{member("troodontidae", 346, 200, 84)}
{member("dromaeosauridae", 142, 314, 118)}{member("laridae", 338, 314, 94)}"""
save(__file__, ART)
