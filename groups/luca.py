"""All of life together: palm, pigeon and mushroom on land, a fish and bacteria in the water."""
from _group import *

ART = f"""{field(110)}
{member("arecaceae", 110, 202, 158)}{member("columbiformes", 265, 202, 79)}{member("agaricomycetes", 375, 202, 87)}{pool(214)}
{member("scombridae", 142, 326, 98)}{member("gammaproteobacteria", 339, 326, 98)}"""
save(__file__, ART)
