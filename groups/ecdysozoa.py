"""Dragonfly, scorpion, water bear and crab."""
from _group import *

ART = f"""{field(120, *SAVANNA)}
{member("odonata", 330, 110, 98)}
{member("scorpiones", 120, 206, 116)}
{member("tardigrada", 140, 316, 104)}{member("brachyura", 337, 316, 104)}"""
save(__file__, ART)
