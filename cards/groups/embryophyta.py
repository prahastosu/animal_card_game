"""Liverwort, hornwort, moss, horsetail and a rose."""
from _group import *

ART = f"""{leafy()}
{member("marchantiophyta", 127, 168, 146)}{member("anthocerotophyta", 329, 168, 146)}
{member("bryophyta", 103, 322, 122)}{member("equisetales", 243, 322, 122)}{member("rosaceae", 363, 322, 122)}"""
save(__file__, ART)
