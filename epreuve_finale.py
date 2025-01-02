import json
import random

def lire_salle_de_tresor(fichier):
    with open(fichier, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def salle_De_Tresor():
        chemin_salle='Data/indiceSalle.json'
        jeu_tv=lire_salle_de_tresor(chemin_salle)
        annees=list(jeu_tv.keys)
        annee=random.choice(annees)
        emission=random.choice(jeu_tv[annee])
        indices=emission["indices"]
        mot_code=emission["mot_code"]
        print("Voici vos premiers indices :")
        for i in range(3):
            if i<len(indices):
                print(f"{i + 1}. {indices[i]}")
            else:
                print(f"{i + 1}. (Pas d'indice)")

            indices_index=3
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
                    if indices_index<len(indices):
                        print("Voici vos indices suplémentaires: {} ".format(indices))
                        indices_index+=1
                else:
                    print("Vous avez perdu,")
                    print("Vous n'avez plus d'essai possible")
                    print("le mot_code était: {}".format(mot_code))
                if reponse_correct:
                    print("Bravo ! Vous avez gagnez bravo à vous ")
                else:
                    print("Dommage ! Vous avez échouez ")

print(salle_De_Tresor())