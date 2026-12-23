"""Oarfish, salmon, pike, cod and a lanternfish."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#5b9fc0"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#8cc6da"/>
{member("lampriformes", 122, 170, 152)}{member("salmoniformes", 324, 170, 121)}
{member("myctophiformes", 350, 226, 62)}
{member("esociformes", 127, 318, 81)}{member("gadiformes", 343, 318, 81)}"""
save(__file__, ART)
