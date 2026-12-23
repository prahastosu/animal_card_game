"""Monarch butterfly, wolf and snail on land, tuna and octopus in the sea."""
from _group import *

ART = f"""{field(120)}
{member("nymphalidae", 330, 96, 80)}
{member("caninae", 110, 212, 132)}{member("stylommatophora", 320, 212, 79)}{pool(222)}
{member("scombridae", 143, 326, 92)}{member("octopodiformes", 337, 326, 92)}"""
save(__file__, ART)
