"""Dome-headed, tusked and sabre-toothed therapsids with a living hedgehog."""
from _group import *

ART = f"""{field(184, *SAVANNA)}
{member("dinocephalia", 118, 214, 140)}{member("anomodontia", 334, 220, 106, flip=True)}{member("gorgonopsia", 120, 316, 100)}{member("eulipotyphla", 346, 316, 88)}"""
save(__file__, ART)
