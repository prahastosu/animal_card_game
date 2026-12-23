"""Extinct dinosaurs in grey with a living one in colour: a blue jay, because birds are dinosaurs."""
from _group import *

ART = f"""<rect width="448" height="333" fill="#ece9e3"/><path d="M0 226 C100 190 200 210 280 222 C350 204 410 206 448 214 V333 H0Z" fill="#dcd7cd"/>{ground()}
{member("diplodocidae", 214, 244, 224)}{member("tyrannosaurinae", 352, 290, 128, flip=True)}{member("stegosauria", 92, 306, 112)}{member("chasmosaurinae", 236, 318, 86)}{member("corvidae", 240, 244, 40, flip=True)}"""
save(__file__, ART)
