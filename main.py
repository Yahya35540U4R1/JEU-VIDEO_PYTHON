from pymongo import MongoClient
import random

# Connexion à MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["jeu_rpg"]
personnages = list(db["personnages"].find())
monstres = list(db["monstres"].find())
scores = db["scores"]

# Afficher top 3 scores
def afficher_classement():
    print("\n=== CLASSEMENT ===")
    top = list(scores.find().sort("score", -1).limit(3))
    if len(top) == 0:
        print("Aucun score.")
    i = 0
    while i < len(top):
        print(str(i+1) + " - " + top[i]["nom"] + " : " + str(top[i]["score"]))
        i += 1

# Choisir équipe
def choisir_equipe():
    equipe = []
    print("\n=== CHOISIS 3 PERSONNAGES ===")
    i = 0
    while i < len(personnages):
        p = personnages[i]
        print(f"{i+1} - {p['nom']} | ATK:{p['attaque']} DEF:{p['defense']} PV:{p['pv']}")
        i += 1
    while len(equipe) < 3:
        choix = input("Choisis un numéro : ")
        if choix.isdigit():
            choix = int(choix)-1
            if 0 <= choix < len(personnages) and personnages[choix]["nom"] not in [x["nom"] for x in equipe]:
                equipe.append(dict(personnages[choix]))
                print(personnages[choix]["nom"] + " ajouté.")
            else:
                print("Numéro invalide ou déjà choisi.")
        else:
            print("Entre un chiffre.")
    return equipe

# Vérifier si équipe morte
def equipe_morte(equipe):
    morts = 0
    i = 0
    while i < len(equipe):
        if equipe[i]["pv"] <= 0:
            morts += 1
        i += 1
    return morts == 3

# Combat
def lancer_combat(equipe):
    score = 0
    while not equipe_morte(equipe):
        monstre_base = random.choice(monstres)
        monstre = dict(monstre_base)
        print(f"\n=== VAGUE {score+1} === Monstre: {monstre['nom']} PV:{monstre['pv']} ATK:{monstre['attaque']} DEF:{monstre['defense']}")
        while monstre["pv"] > 0 and not equipe_morte(equipe):
            # personnages attaquent
            i = 0
            while i < len(equipe):
                if equipe[i]["pv"] > 0 and monstre["pv"] > 0:
                    degats = equipe[i]["attaque"] - monstre["defense"]
                    if degats <= 0:
                        degats = 1
                    monstre["pv"] -= degats
                    print(f"{equipe[i]['nom']} attaque {monstre['nom']} et fait {degats} dégâts")
                i += 1
            # monstre attaque
            if monstre["pv"] > 0:
                vivants = [x for x in equipe if x["pv"]>0]
                cible = random.choice(vivants)
                degats = monstre["attaque"] - cible["defense"]
                if degats <= 0:
                    degats = 1
                cible["pv"] -= degats
                if cible["pv"] < 0:
                    cible["pv"] = 0
                print(f"{monstre['nom']} attaque {cible['nom']} et fait {degats} dégâts (PV:{cible['pv']})")
        if monstre["pv"] <= 0:
            print(f"{monstre['nom']} est mort !")
            score += 1
    return score

# Lancer jeu
def demarrer_jeu():
    nom = input("\nEntre ton nom : ")
    while nom == "":
        nom = input("Entre un vrai nom : ")
    equipe = choisir_equipe()
    print("\n=== TON EQUIPE ===")
    i = 0
    while i < len(equipe):
        print(f"{equipe[i]['nom']} PV:{equipe[i]['pv']}")
        i += 1
    score = lancer_combat(equipe)
    print(f"\n=== FIN DE PARTIE === Score : {score}")
    scores.insert_one({"nom": nom, "score": score})
    print("Score enregistré.")
    afficher_classement()

# Menu principal
choix = ""
while choix != "3":
    print("\n====== MENU ======")
    print("1 - Démarrer le jeu")
    print("2 - Voir le classement")
    print("3 - Quitter")
    choix = input("Ton choix : ")
    if choix == "1":
        demarrer_jeu()
    elif choix == "2":
        afficher_classement()
    elif choix == "3":
        print("Au revoir")
    else:
        print("Choix invalide")