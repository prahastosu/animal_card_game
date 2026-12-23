"""Duckbill feeding beside a crested Parasaurolophus."""
from _group import *

ART = f"""{field(178, *GREY)}
{member("lambeosaurinae", 142, 210, 178)}
{member("saurolophinae", 316, 314, 118, flip=True)}"""
save(__file__, ART)
