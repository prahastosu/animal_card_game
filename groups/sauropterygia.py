"""Four extinct swimmers: plesiosaur, pliosaur, nothosaur and placodont."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#c2baab"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#dcd7cd"/>
{member("plesiosauroidea", 111, 150, 104)}{member("pliosauridae", 327, 150, 104)}
{member("nothosauroidea", 100, 305, 97)}{member("placodontia", 316, 305, 97)}"""
save(__file__, ART)
