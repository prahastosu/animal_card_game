"""Night-time early mammals with a living bilby and mouse."""
from _group import *

ART = f"""{field(140, *FOREST)}
{member("morganucodonta-docodonta", 124, 170, 92)}{member("eutriconodonta", 322, 220, 104, flip=True)}{member("peramelemorphia", 112, 314, 112)}{member("myomorpha", 336, 316, 96, flip=True)}"""
save(__file__, ART)
