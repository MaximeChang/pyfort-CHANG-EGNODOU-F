import json
import random

def charger_enigmes(fichier):
    with open (fichier,"r",encoding='utf-8') as file:
        return json.load(file)

def enigme_pere_fouras():
    chemin_enigmes='Data/enigmesPF.json'
    liste_de_enigmes=charger_enigmes(chemin_enigmes)
    enigmes = random.choice(liste_de_enigmes)
    question=enigmes['question']
    solution=enigmes['reponse']
    print("Bienvenue dans Fort Boyard, jeune aventurier ! ")
    print("Vous êtes ici car vous avez réussi chaque épreuve et je vous félicite, mais cette fois ci est un peu différente des autres épreuves")
    print("Vous devez répondre à cette énigme pour avoir une clé! ")
    print("Bonne chance jeune aventurier ")

    print("Voici votre énigme:")
    print(question)
    essais_restants = 3
    while essais_restants > 0:
        reponse_joueur = input("Votre réponse:").strip().lower()
        if reponse_joueur == solution:
            print("Bravo ! C'est la bonne réponse. Vous obtenez une clé !")
        else:
            essais_restants -= 1
            if essais_restants > 0:
                print(f"C'est une réponse incorrect. Il vous reste {essais_restants} essai(s).")
            else:
                print(f"Bien essayer! La bonne réponse était : {solution}.")

print(enigme_pere_fouras())