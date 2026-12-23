"""Tree fern and moss on land, stoneworts and a water lily below."""
from _group import *

ART = f"""{field(96)}
{member("polypodiales-kin", 120, 200, 180)}{member("bryophyta", 330, 200, 125)}{pool(208)}
{member("charophyta", 108, 328, 112)}{member("nymphaeales", 312, 328, 112)}"""
save(__file__, ART)
