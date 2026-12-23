"""Crocodile leaping from the water, alligator and gharial on the bank."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#e6f0da"/>{member("crocodylidae", 262, 176, 168)}<path d="M0 138 C110 126 210 146 300 136 C360 130 410 134 448 130 V333 H0Z" fill="#8cc3c6"/>{line("M20 160 h70 M330 154 h84 M150 170 h60", 4, "#c4e4e0")}
<path d="M0 228 C120 212 330 224 448 212 V333 H0Z" fill="#cdb27a"/><path d="M0 284 C140 272 320 282 448 272 V333 H0Z" fill="#b3935a"/>
{member("alligatoridae", 156, 244, 84)}{member("gavialidae", 290, 324, 76, flip=True)}"""
save(__file__, ART)
