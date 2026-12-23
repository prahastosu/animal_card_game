"""Chalk shells, a glass star and a net of green cells."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#5b9fc0"/><path d="M0 0 H448 V40 C330 62 220 30 110 50 C60 58 30 54 0 46Z" fill="#8cc6da"/>
{member("foraminifera", 128, 170, 150)}{member("radiolaria", 328, 170, 150)}
{member("cercozoa", 224, 322, 144)}"""
save(__file__, ART)
