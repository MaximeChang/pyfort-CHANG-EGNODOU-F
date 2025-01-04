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


def epreuve_logique():
    epreuves = [jeu_nim, jeu_tictactoe]
    epreuve = random.choice(epreuves)
    return epreuve()