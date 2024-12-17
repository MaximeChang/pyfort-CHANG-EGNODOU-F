from maths import *


def bonneteau ():
    gobelets = [A, B, C]
    print("Bienvenue à Fort Boyard, courageux aventuriers ! "
          "Aujourd'hui, vous allez affronter une épreuve qui mettra à l'épreuve votre sens de l'observation et votre rapidité d'esprit : le Bonneteau. "
          "Devant vous se trouvent trois gobelets. Sous l'un de ces gobelets se cache la clé. "
          "Votre défi est simple, mais attention, il va falloir être très attentif car vous avez le droit qu'à 2 tentatives. "
          "Je vais mélanger les gobelets rapidement, et vous devrez suivre des yeux celui sous lequel se trouve la clé. "
          "Quand j'aurai fini de mélanger, vous devrez désigner le gobelet que vous pensez être le bon. "
          "Si vous choisissez correctement, vous gagnerez la clé précieuse pour avancer dans votre quête vers le trésor du fort. "
          "Mais si vous vous trompez, vous n'aurez plus qu'une seule tentative. "
          "Concentrez-vous, utilisez votre esprit, et surtout, ne laissez pas vos yeux vous tromper. "
          "Êtes-vous prêts à relever le défi du Bonneteau ? Allez, c'est parti !")
    print(gobelets)
    tentatives = 2
    cle = random.choice(gobelets)
    while tentatives > 0:
        print(tentatives)
        jeu = random.choice(gobelets)
        if cle == jeu :
            print("Bien joués courageux avanturiers, vous avez trouvé la clé !")
            return True
        else:
            print("Dommage, ce n'était pas le bon gobelet. Il ne vous retse qu'une seule tentative.")
            tentatives -= 1
    if tentatives == 0:
        print("Vous avez échouez chers avanturiers, vous avez atteint le nombre de tentatives autorisées. Le bon gobelet était :", cle)
        return False