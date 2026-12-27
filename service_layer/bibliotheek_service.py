# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 17:11:42 2026

@author: thorb
"""
from datetime import date
from data_layer.database import zoek_boek, wijzig_uitlening, alle_leden

def leen_uit(database_pad, boek_id, lid_id):
    boek = zoek_boek(database_pad, boek_id)
    if boek is None: 
        return "Boek is niet gevonden"
    if boek.lid_id is not None:
        return "DIt boek is al uitgeleend"
    if lid_id not in [lid.id for lid in alle_leden(database_pad)]:
        return "Lid niet gevonden"
    wijzig_uitlening(database_pad, boek_id, lid_id, date.today())
    return "Boek uitgeleend"

def breng_terug(database_pad, boek_id):
    boek = zoek_boek(database_pad, boek_id)
    if boek is None:
        return "boek niet gevonden"
    if boek.lid_id is None:
        return "Dit boek is niet uitgeleend"
    wijzig_uitlening(database_pad, boek_id, None, None)
    return "Boek teruggebracht"