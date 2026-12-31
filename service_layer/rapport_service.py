# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 13:22:59 2026

@author: thorb
"""

import csv
from data_layer.database import alle_boeken

def maak_rapport(database_pad):
    with open("rapport.csv", "w", newline='') as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["Id", "Titel", "Auteur", "Lid id", "Uitleendatum"])
        for boek in alle_boeken(database_pad):
            if boek.lidId is not None:
                writer.writerow([boek.id, boek.titel, boek.auteur, boek.lidId, boek.uitleendatum])
    return "rapport.csv van UITGELEENDE boeken is gemaakt \n(zal leeg zijn als er geen boeken uitgeleend zijn!)"