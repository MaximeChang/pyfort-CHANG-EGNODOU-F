import json
import random
def charger_enigmes(fichier):
    with open(fichier, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def enigne_pere_fouras():
    chemin_enigmes='Data/enigmesPF.json'
    liste_de_enigmes=charger_enigmes(chemin_enigmes)
    enigmes = random.choice(liste_de_enigmes)
    question=enigmes['question']
    solution=enigmes['reponse']
    print("Bienvenu dans Fort Boyard! ")
    print("Vous devez répondre à cette énigme pour avoir une clé! ")
    print("Voici votre énigme:")
    print(question)
    nb_tentatives = 3

    while nb_tentatives>0:
        print("enigme:{}".format(question))
        reponse = input("Votre réponse : ").lower()
        if reponse==solution:
            print("Correct! Vous gagnez une clé")
            return True
        else:
            nb_tentatives-=1
        if nb_tentatives!=0 :
            print("La réponse est incorrect, il vous reste {} essai".format(nb_tentatives))
        else:
            print("Vous avez perdu, vous n'avez plus de tentative. La solution était :  {}" .format(solution))
            return False
print(enigne_pere_fouras())