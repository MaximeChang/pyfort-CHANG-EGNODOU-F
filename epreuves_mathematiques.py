from math import *
import random

def factorielle(n):
    resultat=1
    if n < 0:
        return("Donner un autre entier:")
    else :
        for i in range(1,n+1):
            resultat*=i
    return resultat

def epreuve_math_factorielle():
    n=random.randint(1, 10)
    print("Epreuve de mathématique: Calculer la fonctorielle de " + str(n) + ".")
    resultat_1=factorielle(n)
    resultat=int(input("Votre réponse: "))
    if resultat == resultat_1:
        print("Correct! Vous gagnez une clé")
        return True
    else:
        print("Perdu, Essayer encore une fois ")
        return False


import random


def resoudre_equation_lineaire():
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    solution = -b / a
    return a, b, solution


def epreuve_math_equation():
    a, b, solution = resoudre_equation_lineaire()
    print("Épreuve de Mathématiques:Résoudre l'équation de "+str(a) +" x" +" +"+str(b)+"=0")

    # Demander la réponse de l'utilisateur
    reponse = input("Quelle est la valeur de x ? ")
    solution1 = f"{solution:.1f}"

    # Comparer la réponse avec la solution
    if reponse == solution1:
        print("Correct! Vous gagnez une clé.")
        return True
    else:
        print("Perdu!Vous n'avez gagné aucune clé.")
        return False


def est_premier(n):
    for i in range(2,n):
        if n%i==0:
            return False
        return True
def premier_plus_proche(n):
    res=1
    if est_premier(n):
        return n
    return premier_plus_proche(n + 1)

def epreuve_math_premier():
    n=random.randint(10,20)
    print("Epreuve de mathématique: Trouver le nombre premier le plus proche de " + str(n) + ".")
    result=premier_plus_proche(n)
    reponse=float(input("Votre réponse :"))
    if reponse==result:
        print("Correct! Vous gagnez une clé")
        return True
    else:
        print("Perdu, Essayer encore une fois ")
        return False

def epreuve_roulette_mathematique():
    nombres = [random.randint(1, 20) for _ in range(5)]
    operation = random.choice(["addition", "soustraction", "multiplication"])
    print("Nombre sur la roulette:" + str(nombres))
    print("Calculez le résultat en combinant ces nombres avec une " + operation)
    reponse = int(input("Votre réponse : "))
    bonne_reponse = None

    if operation == "addition":
        bonne_reponse = sum(nombres)
    elif operation == "soustraction":
        bonne_reponse = nombres[0]
        for nombre in nombres[1:]:
            bonne_reponse -= nombre
    elif operation == "multiplication":
            bonne_reponse = 1
            for nombre in nombres:
                bonne_reponse *= nombre
    if reponse == bonne_reponse:
        print("Correct! Vous gagnez une clé")
        return True
    else:
        print("Perdu, Essayer encore une fois ")
        return False

def epreuve_math():
    epreuves=[epreuve_math_factorielle,epreuve_math_equation,epreuve_math_premier,epreuve_roulette_mathematique]
    epreuve=random.choice(epreuves)
    return epreuve()
