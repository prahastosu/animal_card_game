"""Chameleon, crocodile and an early araeoscelid on the shore, ichthyosaur in the water."""
from _group import *

ART = f"""{field(72, *SAVANNA)}
{member("araeoscelidia", 127, 110, 90)}{member("chamaeleonidae", 324, 110, 90)}
{member("gavialidae", 224, 212, 92)}{pool(230)}
{member("ichthyosauria", 224, 322, 80)}"""
save(__file__, ART)
