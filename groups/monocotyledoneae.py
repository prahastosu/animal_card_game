"""Yam vine, orchid, lily, palm, pineapple and daffodil with onion."""
from _group import *

ART = f"""{leafy()}
{member("dioscoreales", 86, 166, 103)}{member("orchidaceae", 252, 166, 103)}{member("liliales", 390, 166, 103)}
{member("arecaceae", 73, 322, 111)}{member("bromeliaceae", 215, 322, 111)}{member("amaryllidaceae", 365, 322, 111)}"""
save(__file__, ART)
