"""Rhynchosaur, long-necked Tanystropheus, Erythrosuchus and a living secretary bird."""
from _group import *

ART = f"""{field(173, *SAVANNA)}
{member("tanystropheidae", 145, 205, 107)}{member("sagittariidae", 361, 205, 118)}
{member("erythrosuchidae", 116, 314, 92)}{member("rhynchosauria", 324, 314, 92, flip=True)}"""
save(__file__, ART)
