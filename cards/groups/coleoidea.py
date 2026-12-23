"""Octopus, squid and an extinct belemnite."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#5b9fc0"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#8cc6da"/>
{member("decapodiformes", 150, 172, 150)}
{member("octopodiformes", 115, 322, 152)}
{member("belemnoidea", 335, 264, 54)}"""
save(__file__, ART)
