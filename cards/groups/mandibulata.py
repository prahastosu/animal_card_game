"""Ladybird and millipede on land, lobster in the water."""
from _group import *

ART = f"""{field(80, *FOREST)}
{member("coccinellidae", 87, 166, 136)}{member("diplopoda", 299, 166, 102)}{pool(178)}
{member("astacidea", 224, 324, 130)}"""
save(__file__, ART)
