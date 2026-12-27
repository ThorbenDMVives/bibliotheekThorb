# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 17:41:29 2026

@author: thorb
"""

from dataclasses import dataclass


@dataclass
class boek:
    id: int
    titel: str
    auteur: str
    lid_id: int
    uitleendatum: str