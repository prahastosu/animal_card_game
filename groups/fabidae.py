"""Pea pod, rose with apple, figs, acorns and a pumpkin."""
from _group import *

ART = f"""{leafy()}
{member("fabaceae", 142, 164, 133)}{member("rosaceae", 358, 164, 133)}
{member("moraceae-urticaceae", 85, 322, 98)}{member("fagales", 210, 322, 83)}{member("cucurbitaceae", 348, 322, 98)}"""
save(__file__, ART)
