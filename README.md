# Bibliotheek

Een command line applicatie om een kleine bibliotheek te beheren. Je ziet
welke boeken er zijn, je kunt ze uitlenen en terugbrengen, en je kunt een
rapport maken van de uitgeleende boeken.

# Functionaliteiten

- Alle boeken tonen
- Een boek uitlenen aan een lid
- Een boek terugbrengen
- Een CSV-rapport maken van de uitgeleende boeken (rapport.csv)

# Installatie

vereist: python 3.10 of hoger

1. Maak in de hoofdmap een map "data" en zet daarin de database "bibliotheekDB.db"

2. kopieer "settings_kopie.py" naar "settings.py" zodat de code blijft werken

3. start applicatie vanuit de hoofdmap: python main.py (cmd)

# Instellingenbestand

settings.py:

```python
database_pad = "data/bibliotheekDB.db"
```
# Databasestructuur

Boek
| Kolom | Type | Uitleg |
|---|---|---|
| Id | INTEGER | primary key |
| Titel | TEXT | verplicht |
| Auteur | TEXT | verplicht |
| LidId | INTEGER | lid dat het boek heeft, leeg = beschikbaar |
| Uitleendatum | TEXT | datum van uitlenen |


Lid
| Kolom | Type | Uitleg |
|---|---|---|
| Id | INTEGER | primary key |
| Naam | TEXT | verplicht |
| Email | TEXT | uniek |




