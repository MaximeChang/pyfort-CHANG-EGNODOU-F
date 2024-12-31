import json
import random

def lire_salle_de_tresor(fichier):
    with open(fichier, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def salle_De_Tresor():
    chemin_salle='Data/indiceSalle.json'
    jeu_tv=lire_salle_de_tresor(chemin_salle)
    annee=list(jeu_tv.keys)
    annees=random.choice(annee)
    emission=random.choice(jeu_tv[annee])
    indices=emission["indices"]
    mot_code=emission["mot_code"]
    print("Voici vos 3 premiers indices :")
    for i in range(3):


        compteur_essais=3
        reponse_correct=False

    while compteur_essais>0:
        reponse=int(input("Votre réponse :"))
        if reponse==mot_code:
            reponse_correct=True
        else:
            compteur_essais-=1
            if compteur_essais>0:
                print("Il vous reste {} essais".format(compteur_essais))
                print("Voici vos indices suplémentaires: {} ".format(indices))

            else:
                print("Vous avez perdu,")
                print("Vous n'avez plus d'essai possible")
                print("le mot_code était: {}".format(mot_code))
    if reponse_correct==True:
        print("Bravo ! Vous avez gagnez bravo à vous ")
    else:
        print("Dommage ! Vous avez échouez ")

print(salle_De_Tresor())