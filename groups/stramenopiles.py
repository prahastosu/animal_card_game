"""Kelp forest with a round diatom and golden algae."""
from _group import *

ART = f"""{seabed()}
{member("phaeophyceae", 120, 336, 344)}
{member("bacillariophyta", 356, 156, 122)}
{member("chrysophyceae", 350, 312, 132)}"""
save(__file__, ART)
