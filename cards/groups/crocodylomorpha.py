"""Land runner, plant-eating notosuchian and gharial, with a finned swimmer in the water."""
from _group import *

ART = f"""{field(78, *SAVANNA)}
{member("sphenosuchia", 131, 116, 96)}{member("notosuchia", 328, 116, 76)}
{member("gavialidae", 224, 212, 76)}{pool(230)}
{member("thalattosuchia", 224, 322, 76)}"""
save(__file__, ART)
