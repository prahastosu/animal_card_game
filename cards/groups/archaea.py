"""Square, round and rod-shaped archaea with a mushroom and a frog, which grew out of them."""
from _group import *

ART = f"""{lens()}
{member("halobacteria", 103, 164, 131)}{member("thermococci", 319, 164, 131)}
{member("methanogens", 112, 320, 80)}{member("agaricomycetes", 282, 320, 80)}{member("hylidae", 393, 320, 68)}"""
save(__file__, ART)
