"""Whale shark, hammerhead, horn shark and dogfish."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#5b9fc0"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#8cc6da"/>
{member("orectolobiformes", 126, 168, 100)}{member("carcharhiniformes", 342, 168, 125)}
{member("heterodontiformes", 111, 316, 109)}{member("squaliformes", 327, 316, 109)}"""
save(__file__, ART)
