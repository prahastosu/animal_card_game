"""Backboned animals together: shark, eagle, elephant, tortoise and tree frog."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#d9ecf3"/><path d="M0 150 C90 122 190 138 270 150 C340 130 400 134 448 142 V333 H0Z" fill="#b5d3b0"/>
<path d="M0 226 C120 214 320 222 448 214 V333 H0Z" fill="#7faa55"/>{member("elephantidae", 304, 246, 178)}{member("accipitridae", 116, 118, 104)}{member("testudinidae", 96, 246, 96)}
<path d="M0 262 C110 250 210 272 300 262 C360 256 410 262 448 258 V333 H0Z" fill="#6fb3c8"/>{line("M24 288 h60 M350 316 h60 M20 320 h40", 4, "#b5dfe9")}{member("carcharhiniformes", 200, 326, 92, rot=24)}<ellipse cx="392" cy="292" rx="52" ry="10" fill="#5a9a4c"/>{member("hylidae", 392, 296, 72, flip=True)}"""
save(__file__, ART)
