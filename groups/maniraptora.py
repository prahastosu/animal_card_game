"""Feathered dinosaurs: nesting Oviraptor cousin, Therizinosaurus and raptor, with a living flamingo."""
from _group import *

ART = f"""{field(174, *FOREST)}
{member("therizinosauria", 129, 206, 160)}{member("mirandornithes", 339, 206, 136)}
{member("oviraptorosauria", 119, 314, 104)}{member("dromaeosauridae", 314, 314, 104)}"""
save(__file__, ART)
