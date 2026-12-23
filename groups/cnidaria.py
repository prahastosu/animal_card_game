"""Jellyfish above a sea anemone, a sea fan and a brain coral."""
from _group import *

ART = f"""{seabed()}
{member("scyphozoa", 132, 176, 156)}{member("hydrozoa", 322, 176, 156)}
{member("actiniaria", 74, 316, 97)}{member("octocorallia", 195, 316, 97)}{member("scleractinia", 345, 316, 77)}"""
save(__file__, ART)
