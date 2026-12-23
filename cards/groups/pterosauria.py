"""Three pterosaurs: long-tailed, crested and comb-toothed."""
from _group import *

ART = f"""{field(144, *GREY)}
{member("rhamphorhynchoidea", 110, 140, 120)}
{member("ornithocheiroidea", 335, 176, 100)}
{member("ctenochasmatoidea", 210, 314, 140)}"""
save(__file__, ART)
