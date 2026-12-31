# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 15:29:51 2026

@author: thorb
"""

import sqlite3
from domain_layer.boek import Boek
from domain_layer.lid import Lid

def alle_boeken(database_pad):
    with sqlite3.connect(database_pad) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("SELECT Id, Titel, Auteur, LidId, uitleendatum FROM Boek")
        rows = mijncursor.fetchall()
    return [Boek(*row) for row in rows]

def alle_leden(database_pad):
    with sqlite3.connect(database_pad) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("SELECT Id, Naam, Email FROM Lid")
        rows = mijncursor.fetchall()
    return [Lid(*row) for row in rows]

def zoek_boek(database_pad, boek_id):
    with sqlite3.connect(database_pad) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("SELECT Id, Titel, Auteur, LidId, Uitleendatum FROM Boek WHERE Id = ?", (boek_id,))
        row = mijncursor.fetchone()
    return Boek(*row) if row else None

def wijzig_uitlening(database_pad, boek_id, lid_id, datum):
    with sqlite3.connect(database_pad) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("UPDATE Boek SET LidId = ?, Uitleendatum = ? WHERE Id = ?", (lid_id, datum, boek_id))
        dbconnectie.commit()