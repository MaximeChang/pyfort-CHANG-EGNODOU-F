import json
import random

def charger_enigmes(fichier):
    """
    Charge les énigmes depuis un fichier JSON et retourne une liste de dictionnaires.
    """
    with open(fichier, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def enigme_pere_fouras():
    """
    Simule une rencontre avec le Père Fouras.
    Le joueur a trois tentatives pour répondre correctement à une énigme.
    """
    chemin_enigmes = 'Data/enigmesPF.json'  # Chemin du fichier JSON contenant les énigmes
    liste_de_enigmes = charger_enigmes(chemin_enigmes)

    # Vérifier si des énigmes ont été chargées
    if not liste_de_enigmes:
        print("Impossible de jouer : aucune énigme n'a été chargée.")
        return False

    # Choisir une énigme aléatoire
    enigme = random.choice(liste_de_enigmes)
    question = enigme['question']
    solution = enigme['reponse']

    # Afficher la question
    print("Bienvenue dans l'épreuve du Père Fouras !")
    print("Voici votre énigme :")
    print(question)

    # Initialiser les tentatives
    nb_tentatives = 3

    # Boucle pour les tentatives
    while nb_tentatives > 0:
        reponse = input("Votre réponse : ").strip().lower()  # Normaliser la casse et supprimer les espaces

        if reponse == solution.lower():  # Comparer en ignorant la casse
            print("Correct ! Vous gagnez une clé.")
            return True
        else:
            nb_tentatives -= 1
            if nb_tentatives > 0:
                print(f"La réponse est incorrecte, il vous reste {nb_tentatives} tentative(s).")
            else:
                print(f"Vous avez perdu, vous n'avez plus de tentatives. La solution était : {solution}")
                return False

# Appeler la fonction pour tester
print(enigme_pere_fouras())
