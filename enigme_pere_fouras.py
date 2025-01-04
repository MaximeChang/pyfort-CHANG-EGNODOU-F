import json
import random

def charger_enigmes(fichier):
    with open (fichier,"r",encoding='utf-8') as file:
        return json.load(file)

def enigme_pere_fouras():
    chemin = "Data/enigmesPF.json"
    enigmes = charger_enigmes(chemin)
    enigme = random.choice(enigmes)
    question = enigme['question']
    reponse_attendue = enigme["reponse"].lower()
    print("Le Père Fouras vous pose une énigme")
    print(question)
    essais_restants = 3
    while essais_restants > 0:
        reponse_joueur = input("Votre réponse:").strip().lower()
        if reponse_joueur == reponse_attendue:
            print("Bravo ! C'est la bonne réponse. Vous obtenez une clé !")
        else:
            essais_restants -= 1
            if essais_restants > 0:
                print(f"Incorrect. Il vous reste {essais_restants} essai(s).")
            else:
                print(f"Dommage ! La bonne réponse était : {reponse_attendue}.")

print(enigme_pere_fouras())