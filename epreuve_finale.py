import json
import random

def lire_salle_de_tresor(fichier):
    with open(fichier, 'r', encoding='utf-8') as f:
        return json.load(f)

def salle_De_Tresor():
    print("Vous êtes à une ligne droite de la victoire mais vous devez répondre a cette énigme pour aller à la salle au trésor ")
    print("Vous aurez tout d'abord 3 indices, puis si vous n'y arrivera pas je vous donnerai d'autre indices, si besoin bien sur")
    print("Dans ce cas vous êtes prêt")
    print("C'est parti pour cette dernière épreuve")
    print("Voici vos indices : ")
    jeu = lire_salle_de_tresor("Data/json_data/indicesSalle.json")
    jeu_tv = jeu["Fort Boyard"]
    annee = random.choice(list(jeu_tv.keys()))
    emission = random.choice(list(jeu_tv[annee].keys()))
    indices = jeu_tv[annee][emission]["Indices"]
    mot_code = jeu_tv[annee][emission]["MOT-CODE"].lower()

    for i in range(3):
        print(f" {indices[i]}")

    compteur_essais= 3
    reponse_correcte = False

    while compteur_essais > 0 and not reponse_correcte:
        reponse = input("Entrez votre réponse : ").strip()

        if reponse == mot_code:
            reponse_correcte = True
        else:
            compteur_essais -= 1
            if compteur_essais > 0:
                print(f"Vous n'avez pas trouver la bonne réponse . Il vous reste {compteur_essais} tentatives.")
                if compteur_essais< len(indices):
                    print(f"Voici les indices suplémentaires : {indices[compteur_essais]}")

    if reponse_correcte:
        print("Bien jouer ! Vous avez trouvé le mot_caché et vous avez gagné une clé !")
        return True
    else:
        print("Dommage, vous n'avez pas trouvé le mot_caché.")
        print(f"Le mot_caché correct était : {mot_code}")
        return False

