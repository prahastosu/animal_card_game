"""Life with a nucleus together: amoeba, paramecium, sunflower, toadstool and tree frog."""
from _group import *

ART = f"""{outdoors("#fbf3dc", "#e6dcae", "#8bb765", "#6c9a4c")}{member("amoebozoa", 104, 122, 106)}{member("ciliophora", 356, 122, 108)}
{stalk([(210, 170), (214, 240), (210, 306)], 9)}{foliage(212, 262, -58, 60, 32)}{foliage(212, 274, 58, 60, 32)}{member("asteraceae", 210, 212, 134)}{member("agaricomycetes", 96, 310, 154, only=set(range(2, 21)))}{member("hylidae", 344, 312, 128, flip=True)}"""
save(__file__, ART)
