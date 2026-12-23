"""Slim Albertosaurus running and heavy Tyrannosaurus."""
from _group import *

ART = f"""{field(172, *GREY)}
{member("tyrannosaurinae", 142, 204, 170)}
{member("albertosaurinae", 312, 314, 118, flip=True)}"""
save(__file__, ART)
