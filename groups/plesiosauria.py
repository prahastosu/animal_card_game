"""Long-necked plesiosaur and big-headed pliosaur."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#c2baab"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#dcd7cd"/>
{member("plesiosauroidea", 150, 170, 150)}
{member("pliosauridae", 296, 312, 126, flip=True)}"""
save(__file__, ART)
