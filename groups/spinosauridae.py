"""Baryonyx with a fish on the shore, Spinosaurus swimming."""
from _group import *

ART = f"""{field(180, *GREY)}
{member("baryonychinae", 142, 212, 166)}
{member("spinosaurinae", 320, 296, 126, flip=True)}{pool(270, "#a39c8e", "#cfc9bd")}"""
save(__file__, ART)
