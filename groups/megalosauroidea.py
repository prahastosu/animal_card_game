"""Megalosaurus with a fish-catching Baryonyx."""
from _group import *

ART = f"""{field(173, *GREY)}
{member("megalosauridae", 148, 205, 160)}
{member("baryonychinae", 318, 314, 122, flip=True)}"""
save(__file__, ART)
