"""Four kinds of jellyfish."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#5b9fc0"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#8cc6da"/>
{member("scyphozoa", 137, 166, 152)}{member("cubozoa", 324, 166, 152)}
{member("hydrozoa", 129, 320, 144)}{member("staurozoa", 315, 320, 122)}"""
save(__file__, ART)
