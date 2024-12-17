import random
def factorielle(n):
    resultat=1
    if n < 0:
        return("Donner un autre entier")
    else :
        for i in range(1,n+1):
            resultat*=i
    return resultat
print(factorielle(4))

def epreuve_math_factorielle():
    n=random.randint(1, 10)
    print("Epreuve de mathématique: Calculer la fonctorielle de" +str(n) + ".")
    resultat_1=factorielle(n)
    resultat=int(input("Votre réponse: "))
    if resultat == resultat_1:
        print("Correct! Vous gagnez une clé")
        return True
    else:
        print("Perdu, Essayer encore une fois ")
        return False

def resoudre_equation_lineaire():
    a=random.randint(1,10)
    b=random.randint(1,10)
    solution=-b/a
    return(a,b,solution)

def epreuve_math_equation():
    a, b, solution = resoudre_equation_lineaire()
    print("Epreuve de mathématique: Résoudre l'équation de " + str(a) + "x" + str(b) + "= 0")
    reponse=int(input("Quelle est la valeur de x ? "))
    equation=epreuve_math_equation()
    if equation == resoudre_equation_lineaire():
        return True
    else:
        return False
epreuve_math_equation()



