"""Flowering plants together: sunflower, orchid, rose, apple and strawberry."""
from _group import *

ART = f"""{close("#dcefe0", "#eef7ee")}{stalk([(112, 150), (118, 240), (112, 340)], 11)}{foliage(116, 262, -60, 84, 46)}{foliage(116, 286, 58, 80, 44)}
{member("asteraceae", 112, 200, 186)}{line("M262 160 C310 150 380 156 460 146", 11, "#7a5a3c")}{member("orchidaceae", 326, 156, 144)}{member("rosaceae", 236, 318, 134, only={7})}{member("rosaceae", 352, 310, 128, only={8})}{member("rosaceae", 414, 326, 72, only={9})}"""
save(__file__, ART)
