"""Extinct pareiasaur, tortoise, iguana and ostrich."""
from _group import *

ART = f"""{field(184, *SAVANNA)}
{member("parareptilia", 122, 216, 124)}{member("struthioniformes", 338, 216, 155)}
{member("iguanidae", 124, 314, 92)}{member("testudinidae", 317, 314, 92)}"""
save(__file__, ART)
