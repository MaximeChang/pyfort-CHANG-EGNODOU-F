import json
import random

def lire_salle_de_tresor(fichier):
    with open(fichier, 'r',encoding='utf-8') as f:
        return json.load(f)

def salle_De_Tresor():
    jeu = lire_salle_de_tresor("Data/json_data/indicesSalle.json")
    jeu_tv = jeu["Fort Boyard"]
    annee = random.choice(list(jeu_tv.keys()))
    emission = random.choice(list(jeu_tv[annee].keys()))
    indices = jeu_tv[annee][emission]["Indices"]
    mot_code = jeu_tv[annee][emission]["MOT-CODE"].lower()

    for i in range(3):
        print(f"- {indices[i]}")

    essais_restants = 3
    reponse_correcte = False

    while essais_restants > 0 and not reponse_correcte:
        reponse = input("Entrez votre réponse : ").strip().lower()

        if reponse == mot_code:
            reponse_correcte = True
        else:
            essais_restants -= 1
            if essais_restants > 0:
                print(f"Mauvaise réponse. Il vous reste {essais_restants} tentatives.")
                if essais_restants < len(indices):
                    print(f"Indice supplémentaire : {indices[3 - essais_restants]}")

    if reponse_correcte:
        print("Bravo ! Vous avez trouvé le mot-code et gagné une clé !")
    else:
        print("Dommage, vous n'avez pas trouvé le mot-code.")
        print(f"Le mot-code correct était : {mot_code}")

print(salle_De_Tresor())