# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 15:29:51 2026

@author: thorb
"""

import sqlite3
from klasses.boek import Boek

def alle_boeken(database_pad):
    with sqlite3.connect(database_pad) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("SELECT id, titel, auteur, lidId, uitleendatum FROM Boek")
        rows = mijncursor.fetchall()
    return [Boek(*row) for row in rows]