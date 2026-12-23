"""Red mushroom, jelly fungus, rusty wheat and maize smut."""
from _group import *

ART = f"""{field(134, *FOREST)}
{member("agaricomycetes", 103, 166, 121)}{member("tremellomycetes", 319, 166, 121)}
{member("pucciniomycotina", 125, 324, 150)}{member("ustilaginomycotina", 293, 324, 150)}"""
save(__file__, ART)
