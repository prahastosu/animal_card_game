"""Springtail and earwig on land, water flea and cave remipede in the water."""
from _group import *

ART = f"""{field(84, *FOREST)}
{member("collembola", 116, 168, 134)}{member("dermaptera", 306, 168, 134)}{pool(180)}
{member("branchiopoda", 106, 324, 132)}{member("remipedia", 312, 324, 105)}"""
save(__file__, ART)
