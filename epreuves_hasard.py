from math import *
import random

def bonneteau():
    gobelets = ["A", "B", "C"]
    regles = """
        Bienvenue sur cette épreuve, courageux aventuriers ! 

        Aujourd'hui, vous allez affronter une épreuve qui mettra à l'épreuve votre sens de l'observation et votre rapidité d'esprit : le Bonneteau. 
        Devant vous se trouvent trois gobelets. Sous l'un de ces gobelets se cache la clé. 

        Votre défi est simple, mais attention, il va falloir être très attentif car vous avez le droit qu'à 2 tentatives. 
        Je vais mélanger les gobelets rapidement, et vous devrez suivre des yeux celui sous lequel se trouve la clé. 
        Quand j'aurai fini de mélanger, vous devrez désigner le gobelet que vous pensez être le bon. 

        Si vous choisissez correctement, vous gagnerez la clé précieuse pour avancer dans votre quête vers le trésor du fort. 
        Mais si vous vous trompez, vous n'aurez plus qu'une seule tentative. 

        Concentrez-vous, utilisez votre esprit, et surtout, ne laissez pas vos yeux vous tromper. 
        Êtes-vous prêts à relever le défi du Bonneteau ? Allez, c'est parti !

        """
    print(regles)
    print(gobelets)
    tentatives = 2
    cle = random.choice(gobelets)
    while tentatives > 0:
        jeu_valide = False
        print("Vous avez {} tentative(s)\n".format(tentatives))

        while not jeu_valide:
            jeu = str(input("Faites votre choix : "))
            if not (97 <= ord(jeu) <= 99 or 65 <= ord(jeu) <= 67):
                print("Vous avez sélectionné un gobelet inexistant. Veuillez choisir un gobelet existant.\n")
            else:
                jeu_valide = True

        if 97 <= ord(jeu) <= 122:
            maj = ord(jeu) - 32
            jeu = chr(maj)

        if cle == jeu:
            print("Bien joué courageux avanturiers, vous avez trouvé la clé !")
            return True

        else:
            if tentatives == 2:
                print("Dommage, ce n'était pas le bon gobelet. Il ne vous reste qu'une seule tentative.")
                tentatives -= 1
            elif tentatives == 1:
                print("Dommage, ce n'était pas le bon gobelet. Vous n'avez plus de tentatives")
                tentatives -= 1
    if tentatives == 0:
        print("Vous avez échouez chers avanturiers, vous avez atteint le nombre de tentatives autorisées. Le bon gobelet était :", cle)
        return False


def jeu_lance_des():
    regles = """
        Bienvenue sur cette épreuve, courageux aventuriers ! 

        Le but de cette épreuve est simple : 
        Le joueur et le maître du jeu lancent chacun deux dés. Le premier à obtenir un 6 remporte la partie, avec un maximum de trois essais.

        Concentrez-vous, utilisez votre esprit, et surtout, que la chance soit avec vous. 
        Êtes-vous prêts à relever le défi du Lancer de dé ? Allez, c'est parti !
        """
    print(regles)
    for i in range(1, 4):
        nombre_essais_restant = 3
        print("Essai {} sur {}".format(i, nombre_essais_restant))
        input("Appuyez sur la touche 'Entrée' pour lancer les dés.")
        de_joueur = (random.randint(1, 6), random.randint(1, 6))
        print("Résultats du joueur : {}".format(de_joueur))
        if de_joueur[0] == 6 or de_joueur[1] == 6 :
            print("Bien joués courageux avanturiers, vous avez fait un 6 ! Vous méritez la clé !")
            return True
        de_maitre = (random.randint(1, 6), random.randint(1, 6))
        print("Résultats du maître du jeu : {}".format(de_maitre))
        if de_maitre[0] == 6 or de_maitre[1] == 6 :
            print("Quel dommage chers avanturiers, le maître du jeu a remporté la partie. Vous remporterez la clé une prochaine fois.")
            return False
        print("Aucun 6 obtenu, on passe au prochain essai.\n")
    print("Aucun joueur n'a obtenu un 6 après trois essais, malheuresement c'est un match nul. Vous remporterez la clé une prochaine fois.")
    return False

def epreuve_hasard():
    epreuves = [bonneteau, jeu_lance_des]
    epreuve = random.choice(epreuves)
    return epreuve()