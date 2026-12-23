"""Two horned giants face to face."""
from _group import *

ART = f"""{field(168, *GREY)}
{member("centrosaurinae", 140, 200, 156)}
{member("chasmosaurinae", 300, 314, 126, flip=True)}"""
save(__file__, ART)
