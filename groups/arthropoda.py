"""Bumblebee, centipede and scorpion on land, trilobite and hermit crab in the water."""
from _group import *

ART = f"""{field(104, *SAVANNA)}
{member("anthophila", 350, 92, 82)}
{member("scorpiones", 117, 208, 120)}{member("chilopoda", 324, 208, 120)}{pool(220)}
{member("trilobita", 110, 326, 98)}{member("anomura", 297, 326, 98)}"""
save(__file__, ART)
