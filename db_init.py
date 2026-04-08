from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["jeu_rpg"]

personnages_collection = db["personnages"]
monstres_collection = db["monstres"]
scores_collection = db["scores"]

# On vide les anciennes données
personnages_collection.delete_many({})
monstres_collection.delete_many({})
scores_collection.delete_many({})

# 10 personnages
personnages = [
    {"nom": "Guerrier", "attaque": 15, "defense": 10, "pv": 100},
    {"nom": "Mage", "attaque": 20, "defense": 5, "pv": 80},
    {"nom": "Archer", "attaque": 18, "defense": 7, "pv": 90},
    {"nom": "Voleur", "attaque": 22, "defense": 8, "pv": 85},
    {"nom": "Paladin", "attaque": 14, "defense": 12, "pv": 110},
    {"nom": "Sorcier", "attaque": 25, "defense": 3, "pv": 70},
    {"nom": "Chevalier", "attaque": 17, "defense": 15, "pv": 120},
    {"nom": "Moine", "attaque": 19, "defense": 9, "pv": 95},
    {"nom": "Berserker", "attaque": 23, "defense": 6, "pv": 105},
    {"nom": "Chasseur", "attaque": 16, "defense": 11, "pv": 100}
]

# 10 monstres
monstres = [
    {"nom": "Gobelin", "attaque": 10, "defense": 5, "pv": 50},
    {"nom": "Orc", "attaque": 20, "defense": 8, "pv": 120},
    {"nom": "Dragon", "attaque": 35, "defense": 20, "pv": 300},
    {"nom": "Zombie", "attaque": 12, "defense": 6, "pv": 70},
    {"nom": "Troll", "attaque": 25, "defense": 15, "pv": 200},
    {"nom": "Spectre", "attaque": 18, "defense": 10, "pv": 100},
    {"nom": "Golem", "attaque": 30, "defense": 25, "pv": 250},
    {"nom": "Vampire", "attaque": 22, "defense": 12, "pv": 150},
    {"nom": "Loup-garou", "attaque": 28, "defense": 18, "pv": 180},
    {"nom": "Squelette", "attaque": 15, "defense": 7, "pv": 90}
]

personnages_collection.insert_many(personnages)
monstres_collection.insert_many(monstres)

print("Base de données initialisée avec succès !")