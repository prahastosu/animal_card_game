"""Elephant in front of three extinct relatives."""
from _group import *

ART = f"""{field(146, *SAVANNA)}
{member("deinotheriidae", 96, 178, 130)}{member("mammutidae", 340, 176, 128, flip=True)}{member("elephantidae", 292, 314, 184)}{member("gomphotheriidae", 78, 312, 80)}"""
save(__file__, ART)
