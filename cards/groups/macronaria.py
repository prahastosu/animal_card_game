"""Camarasaurus, Brachiosaurus and an armoured titanosaur."""
from _group import *

ART = f"""{field(180, *GREY)}
{member("brachiosauridae", 116, 212, 181)}{member("camarasauridae", 332, 212, 145, flip=True)}
{member("titanosauria", 224, 314, 104)}"""
save(__file__, ART)
