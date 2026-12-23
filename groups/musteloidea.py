"""Red panda on a branch, skunk, raccoon and stoat."""
from _group import *

ART = f"""{field(214, *FOREST)}{bough("M230 84 C310 76 390 84 460 70")}
{member("ailuridae", 344, 150, 136)}{member("mephitidae", 250, 284, 130)}{member("procyonidae", 84, 306, 148)}{member("mustelinae", 352, 316, 78)}"""
save(__file__, ART)
