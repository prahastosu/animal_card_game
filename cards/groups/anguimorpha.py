"""Monitor lizard, Gila monster and slow worm on land, mosasaur in the sea."""
from _group import *

ART = f"""{field(72, *SAVANNA)}
{member("varanidae", 130, 110, 90)}
{member("helodermatidae", 136, 206, 73)}{member("anguidae", 348, 206, 88)}{pool(226)}
{member("mosasauridae", 250, 322, 88)}"""
save(__file__, ART)
