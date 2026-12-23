"""Ostrich, cassowary, rhea, tinamou and kiwi."""
from _group import *

ART = f"""{field(182, *SAVANNA)}
{member("struthioniformes", 133, 214, 170)}{member("casuariiformes", 341, 214, 170)}
{member("rheiformes", 91, 316, 92)}{member("tinamiformes-dinornithiformes", 220, 316, 80)}{member("apterygiformes-aepyornithiformes", 352, 316, 64)}"""
save(__file__, ART)
