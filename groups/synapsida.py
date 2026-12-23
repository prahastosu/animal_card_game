"""Mammal line, old to new: Dimetrodon, a barrel-bodied caseid, a sabre-toothed gorgonopsian and a hare."""
from _group import *

ART = f"""{field(184, *SAVANNA)}
{member("caseasauria", 338, 214, 84)}{member("sphenacodontidae", 140, 240, 166)}{member("gorgonopsia", 122, 318, 86)}{member("lagomorpha", 346, 316, 108)}"""
save(__file__, ART)
