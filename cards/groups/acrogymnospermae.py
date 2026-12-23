"""Cycad, golden ginkgo leaves, a pine cone and Welwitschia."""
from _group import *

ART = f"""{leafy()}
{member("cycadales", 95, 168, 126)}{member("ginkgoales", 311, 168, 126)}
{member("pinaceae", 88, 322, 103)}{member("gnetales", 304, 322, 103)}"""
save(__file__, ART)
