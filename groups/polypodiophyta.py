"""Tree fern, curled king fern, horsetail and whisk fern."""
from _group import *

ART = f"""{field(150, *FOREST)}
{member("polypodiales-kin", 128, 320, 226)}
{member("marattiales", 336, 164, 142)}
{member("equisetales", 298, 320, 132)}{member("psilotales-ophioglossales", 382, 320, 132)}"""
save(__file__, ART)
