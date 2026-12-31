# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 17:41:29 2026

@author: thorb
"""

from dataclasses import dataclass


@dataclass
class Boek:
    id: int
    titel: str
    auteur: str
    jaar: int | None = None
    lidId: int | None = None
    uitleendatum: str | None = None