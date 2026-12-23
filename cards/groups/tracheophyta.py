"""Extinct first vascular plant, horsetail, spikemoss, lily and a pine cone."""
from _group import *

ART = f"""{leafy()}
{member("rhyniophyta", 85, 168, 150)}{member("equisetales", 216, 168, 150)}{member("liliales", 354, 168, 150)}
{member("selaginellales-isoetales", 115, 322, 130)}{member("pinaceae", 323, 322, 130)}"""
save(__file__, ART)
