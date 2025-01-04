def introduction():
    regles = """
    Bienvenue à Fort Boyard!

    Dans ce jeu, le ou les joueurs doivent accomplir des épreuves pour gagner des clés et déverrouiller la salle du trésor.
    L'objectif est de ramasser trois clés pour accéder à la salle du trésor. 

    Cependant, si le joueur échoue à une épreuve, il ne débloquera pas la clé de l'épreuve. S'il n'a pas de clé après avoir accompli toutes les épreuves, il aura perdu le jeu.

    Bonne chance, et que l'aventure commence courageux avanturiers !
    """
    print(regles)


def composer_equipe():
    equipe = []

    nb_joueurs = int(input("Combien de joueurs souhaitez-vous inscrire dans l'équipe (maximum 3) ? : "))
    while nb_joueurs < 1 or nb_joueurs > 3:
        print("Veuillez réessayer. Le nombre de joueurs doit être entre 1 et 3 !")
        nb_joueurs = int(input("Combien de joueurs souhaitez-vous inscrire dans l'équipe (maximum 3) ? : "))

    for i in range(nb_joueurs):
        nom = input("Nom du joueur {} : ".format(i + 1))
        profession = input("Profession du joueur {} : ".format(i + 1))
        leader = input(
            "Est-ce que le joueur {} est le leader de l'équipe (oui/non) ? : ".format(i + 1)).lower() == 'oui'

        joueur = {"nom": nom, "profession": profession, "leader": leader, "cles_gagnees": 0}

        equipe.append(joueur)

    est_leader = False
    for joueur in equipe:
        if joueur["leader"]:
            est_leader = True

    if not est_leader:
        equipe[0]["leader"] = True

    return equipe


def menu_epreuves():
    print("Choisissez une épreuve parmi les épreuves suivantes : ")
    print("1. Épreuve de Mathématiques")
    print("2. Épreuve de Logique")
    print("3. Épreuve du Hasard")
    print("4. Énigme du Père Fouras")

    choix = int(input("Choix : "))

    while choix < 1 or choix > 4:
        print("Veuillez choisir un numéro entre 1 et 4.")
        choix = int(input("Choix: "))

    return choix


def choisir_joueur(equipe):
    i = 1
    for joueur in equipe:
        if joueur["leader"]:
            role = "Leader"
        else:
            role = "Membre"
        print("{}. {} ({}) - {}".format(i, joueur["nom"], joueur["profession"], role))
        i += 1

    choix = int(input("Entrez le numéro du joueur : "))
    while choix < 1 or choix > len(equipe):
        print("Veuillez entrer un numéro valide.")
        choix = int(input("Entrez le numéro du joueur : "))

    return equipe[choix - 1]


# Bonus

import pathlib


def enregistrer_historique(epreuve, joueur, resultat, cles_obtenues):
    dossier = pathlib.Path('output')
    fichier_historique = dossier / 'historique.txt'

    # Créer le dossier 'output' s'il n'existe pas
    dossier.mkdir(parents=True, exist_ok=True)

    # Formater les données à enregistrer
    donnees = "Epreuve: {}\nJoueur: {}\nProfession: {}\nLeader: {}\nResultat: {}\nCles obtenues: {}\n\n".format(epreuve, joueur['nom'], joueur['profession'],'Oui' if joueur['leader'] else 'Non', resultat, cles_obtenues)

    # Enregistrer les données dans le fichier
    with open(fichier_historique, 'a', encoding='utf-8') as fichier:
        fichier.write(donnees)





