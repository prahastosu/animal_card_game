"""Amphicyon, a bear-dog, roaring with one forepaw up on a fallen log: bear's bulk, dog's face, thick tail."""
from _mammal import *

BODY = [(92, 188, 34), (138, 176, 50), (200, 162, 54), (256, 138, 52), (288, 114, 38)]
TAIL = [(84, 182, 15), (48, 208, 13), (24, 244, 10), (18, 274, 5)]
LOG = shaded("log", "M300 238 H460 V300 H300 C286 290 286 248 300 238Z", "#b3aa99", "#8c826c", "#665d4b", line("M330 256 h60 M350 276 h70", 3, "#665d4b")) + '<ellipse cx="300" cy="269" rx="13" ry="31" fill="#cfc6b2"/><ellipse cx="300" cy="269" rx="6" ry="15" fill="none" stroke="#8c826c" stroke-width="3"/>'
ART = f"""{ground()}
{tailed("tail", TAIL)}
{paw("hf", [(136, 200), (166, 240), (156, 286)], 25, STONE_FAR, claws=INK)}{LOG}{paw("af", [(284, 144), (328, 188), (350, 228)], 24, STONE_FAR, claws=INK)}
{trunk("body", BODY)}
{paw("h", [(106, 196), (142, 242), (122, 289)], 37, STONE, claws=INK)}{paw("a", [(252, 150), (264, 222), (252, 288)], 34, STONE, claws=INK)}
{at(318, 80, -12, ear("e2", -2, -36, 10, 12, 20) + shaded("jaw", "M-14 12 C8 22 34 34 58 46 C66 54 60 64 50 62 C22 58 -8 46 -26 28Z", *STONE_FAR) + '<path d="M-8 10 L74 8 L54 50 C30 40 8 26 -8 10Z" fill="#4a4030"/><path d="M6 26 C22 24 40 36 50 46 C32 44 16 38 6 26Z" fill="#8a7e68"/>' + fangs([(28, 32, -8), (48, 43, -15)]) + shaded("head", "M-44 -10 C-40 -42 -6 -52 18 -42 C34 -36 50 -26 74 -20 C88 -14 90 2 80 10 C60 16 36 16 14 20 C-8 32 -50 24 -44 -10Z", *STONE) + fangs([(28, 15, 8), (40, 14, 8), (67, 12, 16)]) + ear("e", -22, -32, -18, 14, 23) + eye(18, -21, 5.200) + nose(80, -12, 7.500))}"""
save(__file__, ART)
