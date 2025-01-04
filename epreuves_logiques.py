from math import *
import random

# Jeu des Bâtonnets

def affiche_batonnets(n):
    print("Bâtonnets restants :", "|" * n)

def joueur_retrait(n):
    while True:
        retrait = int(input("Combien de bâtonnets voulez-vous retirer (1, 2 ou 3) ? "))
        if 1 <= retrait <= 3 and retrait <= n:
            return retrait
        else:
            print("Veuillez entrer un nombre valide de bâtonnets.")

def maitre_retrait(n):

    # J'ai rajouté des conditions pour que le maître du jeu gagne un peu plus :)

    if n % 4 == 1:
        return 1
    elif n == 7:
        return 2
    elif n == 4:
        return 3
    elif n == 3:
        return 2
    elif n == 2:
        return 1
    else:
        return n % 4

def jeu_nim():
    regles = """
    Bienvenue sur cette épreuve, courageux aventuriers ! 
    
    Le joueur et le maître du jeu (IA) retirent à tour de rôle 1, 2 ou 3 bâtonnets d'un total de 20. 
    Celui qui retire le dernier bâtonnet perd la partie.
    
    Concentrez-vous, utilisez votre esprit, et surtout, soyez méthodique. 
    Êtes-vous prêts à relever le défi des Bâtonnets ? Allez, c'est parti !
    
    """
    print(regles)
    n = 20
    tour_joueur = True

    while n > 0:
        affiche_batonnets(n)
        if tour_joueur:
            print("Tour du joueur.")
            retrait = joueur_retrait(n)
        else:
            retrait = maitre_retrait(n)
            print("Le maître du jeu retire {} bâtonnets.".format(retrait))

        n = n - retrait
        tour_joueur = not tour_joueur

    if tour_joueur:
        print("Bien joués courageux avanturiers, vous avez vaincu le maître du jeu ! Vous méritez la clé !")
        return True
    else:
        print("Quel dommage chers avanturiers, le maître du jeu a remporté la partie. Vous remporterez la clé une prochaine fois.")
        return False




# Jeu du Morpion

def afficher_grille(grille):
    for ligne in grille:
        ligne_affichee = ""
        for case in ligne:
            ligne_affichee += case + " | "
        ligne_affichee = ligne_affichee[:-3]
        print(ligne_affichee)
        print("-" * 9)
    print()

def verifier_victoire(grille, symbole):
    for ligne in grille:
        victoire = True
        for case in ligne:
            if case != symbole:
                victoire = False
        if victoire:
            return True

    for col in range(3):
        victoire = True
        for ligne in range(3):
            if grille[ligne][col] != symbole:
                victoire = False
        if victoire:
            return True

    victoire = True
    for i in range(3):
        if grille[i][i] != symbole:
            victoire = False
    if victoire:
        return True

    victoire = True
    for i in range(3):
        if grille[i][2 - i] != symbole:
            victoire = False
    if victoire:
        return True

    return False


def coup_maitre(grille, symbole):
    if symbole == 'O':
        autre_symbole = 'X'
    else:
        autre_symbole = 'O'

    # Priorité 1: Gagner :)
    for i in range(3):
        for j in range(3):
            if grille[i][j] == " ":
                grille[i][j] = symbole
                if verifier_victoire(grille, symbole):
                    return (i, j)
                grille[i][j] = " "

    # Priorité 2: Bloquer le joueur :(
    for i in range(3):
        for j in range(3):
            if grille[i][j] == " ":
                grille[i][j] = autre_symbole
                if verifier_victoire(grille, autre_symbole):
                    grille[i][j] = " "
                    return (i, j)
                grille[i][j] = " "

    # Priorité 3: Jouer un coup au hasard ¯\_(ツ)_/¯
    coups_possibles = []
    for i in range(3):
        for j in range(3):
            if grille[i][j] == " ":
                coups_possibles.append((i, j))
    return random.choice(coups_possibles)


def est_entier(valeur):
    for char in valeur:
        if char < '0' or char > '9':
            return False
    return True

def tour_joueur(grille):
    coordonnees_valides = False
    while not coordonnees_valides:
        coordonnees = input("Joueur X, c'est à vous. Où voulez-vous placer votre symbole ? ")
        if ',' in coordonnees:
            ligne, colonne = coordonnees.split(',')
            if est_entier(ligne.strip()) and est_entier(colonne.strip()):
                ligne = int(ligne.strip())
                colonne = int(colonne.strip())
                if 0 <= ligne < 3 and 0 <= colonne < 3:
                    if grille[ligne][colonne] == " ":
                        grille[ligne][colonne] = 'X'
                        coordonnees_valides = True
                    else:
                        print("La case est déjà occupée.")
                else:
                    print("Les coordonnées sont invalides.")
            else:
                print("Veuillez entrer des chiffres valides pour les coordonnées.")
        else:
            print("Veuillez entrer les coordonnées sous la forme 'ligne,colonne'.")
    afficher_grille(grille)

def tour_maitre(grille):
    print("Tour de du maître du jeu (O)...")
    ligne, colonne = coup_maitre(grille, 'O')
    grille[ligne][colonne] = 'O'
    afficher_grille(grille)


def grille_complete(grille):
    for ligne in grille:
        for case in ligne:
            if case == " ":
                return False
    return True


def verifier_resultat(grille):
    if verifier_victoire(grille, 'X'):
        return True
    elif verifier_victoire(grille, 'O'):
        return True
    elif grille_complete(grille):
        return True
    return False


def initialiser_grille():
    grille = []
    for _ in range(3): # Le symbole _ permet de faire in boucle for sans valeur d'index (sans indice en gros)
        ligne = []
        for _ in range(3):
            ligne.append(" ")
        grille.append(ligne)
    return grille


def jeu_tictactoe():
    regles = """
    Bienvenue sur cette épreuve, courageux aventuriers ! 

    Le joueur et le maître du jeu (IA) s’a rontent dans une partie classique de morpion. 
    Le premier à aligner trois symboles identiques (horizontalement, verticalement, ou en diagonale) gagne la partie.

    Concentrez-vous, utilisez votre esprit, et surtout, soyez stratégique. 
    Êtes-vous prêts à relever le défi du Morpion ? Allez, c'est parti !

        """
    print(regles)
    grille = initialiser_grille()
    partie_terminee = False
    print("Pour jouer, entrez les coordonnées de votre coup sous forme ligne, colonne (ex: 1,2)")
    afficher_grille(grille)

    while not partie_terminee:
        tour_joueur(grille)
        partie_terminee = verifier_resultat(grille)
        if not partie_terminee:
            tour_maitre(grille)
            partie_terminee = verifier_resultat(grille)

    if verifier_victoire(grille, 'X'):
        print("Bien joués courageux avanturiers, vous avez vaincu le maître du jeu ! Vous méritez la clé !")
        return True
    elif verifier_victoire(grille, 'O'):
        print("Quel dommage chers avanturiers, le maître du jeu a remporté la partie. Vous remporterez la clé une prochaine fois.")
        return False
    else:
        print("Aucun joueur n'a gagné, malheuresement c'est un match nul. Vous remporterez la clé une prochaine fois.")
        return None  # Pour le match match nul



#Bataille navale

def suiv(joueur):
    return (joueur + 1) % 2

def grille_vide():
    grille = []
    for i in range(3):
        ligne = []
        for j in range(3):
            ligne.append(" ")
        grille.append(ligne)
    return grille

def affiche_grille(grille, message):
    print(message)
    for ligne in grille:
        print("| " + " | ".join(ligne) + " |")
    print("-" * 13)

def demande_position():
    position_valide = False
    while not position_valide:
        position = input("Entrez la position (ligne,colonne) entre 1 et 3 (ex: 1,2) : ")
        if "," in position:
            ligne, colonne = position.split(",")
            if ligne and colonne:
                ligne, colonne = int(ligne), int(colonne)
                if 1 <= ligne <= 3 and 1 <= colonne <= 3:
                    position_valide = True
                    return ligne - 1, colonne - 1
        print("Position invalide. Veuillez réessayer.")


def init():
    grille = grille_vide()
    for i in range(2):
        position_valide = False
        while not position_valide:
            print("Bateau {}".format(i + 1))
            ligne, colonne = demande_position()
            if grille[ligne][colonne] == " ":
                grille[ligne][colonne] = "B"
                position_valide = True
            else:
                print("Position déjà occupée. Veuillez choisir une autre position.")
    return grille



def tour(joueur, grille_tirs_joueur, grille_adversaire):
    if joueur == 0:
        print("C'est à votre tour de faire feu !")
        affiche_grille(grille_tirs_joueur, "Rappel de l'historique des tirs que vous avez effectués :")
        ligne, colonne = demande_position()
        if grille_adversaire[ligne][colonne] == "B":
            print("Touché coulé !\n")
            grille_adversaire[ligne][colonne] = "x"
            grille_tirs_joueur[ligne][colonne] = "x"
        else:
            print("Dans l'eau...\n")
            grille_tirs_joueur[ligne][colonne] = "."
    else:
        print("C'est le tour du maître du jeu :")
        ligne, colonne = random.randint(0, 2), random.randint(0, 2)
        print("Le maître du jeu tire en position {},{}".format(ligne + 1, colonne + 1))
        if grille_adversaire[ligne][colonne] == "B":
            print("Touché coulé !\n")
            grille_adversaire[ligne][colonne] = "x"
        else:
            print("Dans l'eau...\n")


def gagne(grille_tirs_joueur):
    cpt = 0
    for ligne in grille_tirs_joueur:
        for case in ligne:
            if case == "x":
                cpt += 1
    return cpt == 2


def jeu_bataille_navale():
    regles = """
        Bienvenue sur cette épreuve, courageux aventuriers ! 

        Le joueur place deux bateaux sur une grille et tente de deviner la position des deux bateaux de son adversaire (le maître du jeu). 
        Le gagnant est celui qui réussit à toucher tous les bateaux adverses.

        Concentrez-vous, utilisez votre esprit, et surtout, soyez intuitif. 
        Êtes-vous prêts à relever le défi de la Bataille Navale ? Allez, c'est parti !

        """
    print(regles)
    grille_joueur = init()
    print()
    affiche_grille(grille_joueur, "Découvrez votre grille de jeu avec vos bateaux :")
    print()

    grille_maitre = grille_vide()
    bateaux_places = 0
    while bateaux_places < 2:
        ligne, colonne = random.randint(0, 2), random.randint(0, 2)
        if grille_maitre[ligne][colonne] == " ":
            grille_maitre[ligne][colonne] = "B"
            bateaux_places += 1

    grille_tirs_joueur = grille_vide()
    grille_tirs_maitre = grille_vide()

    joueur = 0  #0 pour le joueur :), 1 pour le maître du jeu :(

    jeu_termine = False
    while not jeu_termine:
        tour(joueur, grille_tirs_joueur, grille_maitre if joueur == 0 else grille_joueur)
        if gagne(grille_tirs_joueur if joueur == 0 else grille_tirs_maitre):
            if joueur == 0:
                affiche_grille(grille_tirs_joueur, "Voici la grille finale de vos tirs :")
                print("Bien joués courageux avanturiers, vous avez vaincu le maître du jeu à la bataille navale ! Vous méritez la clé !")
                return True
            else:
                print("Quel dommage chers avanturiers, le maître du jeu a remporté la partie ! Vous remporterez la clé une prochaine fois...")
                return False
        joueur = suiv(joueur)



def epreuve_logique():
    epreuves = [jeu_nim, jeu_tictactoe, jeu_bataille_navale]
    epreuve = random.choice(epreuves)
    return epreuve()