# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 12:31:25 2026

@author: thorb
"""

import settings
from data_layer.database import alle_boeken
from service_layer.bibliotheek_service import leen_uit, breng_terug
from service_layer.rapport_service import maak_rapport

def start_menu():
    while True:
        print("1. Boeken tonen  2. Uitlenen  3. Terugbrengen 4. Rapport  0. Stoppen")
        keuze = input("keuze: ")
        
        if keuze == "1":
            for boek in alle_boeken(settings.database_pad):
                print(boek)
        elif keuze == "2":
            boek_id = int(input("Boek id: "))
            lid_id= int(input("Lid id: "))
            print(leen_uit(settings.database_pad, boek_id, lid_id))
        elif keuze == "3":
            boek_id = int(input("Boek id: "))
            print(breng_terug(settings.database_pad, boek_id))
        elif keuze =="4":
            print(maak_rapport(settings.database_pad))
        elif keuze == "0":
            break
        