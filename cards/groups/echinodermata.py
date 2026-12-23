"""Sea lily, starfish, brittle star, sea cucumber and urchin."""
from _group import *

ART = f"""{seabed(130)}
{member("crinoidea", 84, 178, 146)}{member("asteroidea", 230, 178, 131)}{member("ophiuroidea", 369, 178, 124)}
{member("holothuroidea", 124, 316, 118)}{member("echinoidea", 325, 316, 118)}"""
save(__file__, ART)
