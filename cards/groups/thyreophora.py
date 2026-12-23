"""Stegosaurus, Ankylosaurus and a small early armoured dinosaur."""
from _group import *

ART = f"""{field(173, *GREY)}
{member("stegosauria", 130, 205, 153)}{member("basal-thyreophora", 346, 205, 84)}
{member("ankylosauridae", 224, 314, 104)}"""
save(__file__, ART)
