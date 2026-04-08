from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=3000)
    client.server_info()  # Essaie de récupérer les infos du serveur
    print(" MongoDB est connecté !")
except Exception as e:
    print(" MongoDB n'est pas connecté :", e)