"""Eukaryotes that grew out of this line: euglena, paramecium, pansies and a mouse."""
from _group import *

ART = f"""{lens()}
{member("euglenozoa", 130, 160, 130)}{member("ciliophora", 342, 160, 130)}
{member("violaceae", 109, 322, 131)}{member("myomorpha", 325, 322, 131)}"""
save(__file__, ART)
