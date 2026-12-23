"""Scallop, mussels, giant clam and oyster."""
from _group import *

ART = f"""{seabed(120)}
{member("pectinidae", 101, 168, 140)}{member("mytilidae", 305, 168, 140)}
{member("cardiida-venerida", 121, 316, 118)}{member("ostreidae", 334, 316, 118)}"""
save(__file__, ART)
