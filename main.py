from fonctions_utiles import *
from epreuves_mathematiques import *
from epreuves_hasard import *
from epreuve_finale import *
from enigme_pere_fouras import *
from epreuves_logiques import *

if __name__ == '__main__':

    def jeu():
        # Introduction
        introduction()

        # Composition de l'équipe
        equipe = composer_equipe()
        cles_gagnees = 0

        # Boucle des épreuves
        while cles_gagnees < 3:
            choix = menu_epreuves()

            if choix == 1:
                print("\nVous avez choisi l'épreuve de mathématiques.")
                joueur = choisir_joueur(equipe)
                if epreuve_math():
                    print(f"Bravo {joueur['nom']}! Vous avez gagné une clé.")
                    joueur['cles_gagnees'] += 1
                    cles_gagnees += 1
                else:
                    print("Dommage, vous n'avez pas réussi cette épreuve.")

            elif choix == 2:
                print("\nVous avez choisi l'épreuve de logique.")
                joueur = choisir_joueur(equipe)
                if epreuve_logique():
                    print("Bravo {}! Vous avez gagné une clé.".format(joueur['nom']))
                    joueur['cles_gagnees'] += 1
                    cles_gagnees += 1
                else:
                    print("Dommage, vous n'avez pas réussi cette épreuve.")

            elif choix == 3:
                print("\nVous avez choisi l'épreuve de hasard.")
                joueur = choisir_joueur(equipe)
                if epreuve_hasard():
                    print(f"Bravo {joueur['nom']}! Vous avez gagné une clé.")
                    joueur['cles_gagnees'] += 1
                    cles_gagnees += 1
                else:
                    print("Dommage, vous n'avez pas réussi cette épreuve.")

            elif choix == 4:
                print("\nVous avez choisi l'énigme du Père Fouras.")
                joueur = choisir_joueur(equipe)
                if enigme_pere_fouras():
                    print(f"Bravo {joueur['nom']}! Vous avez gagné une clé.")
                    joueur['cles_gagnees'] += 1
                    cles_gagnees += 1
            enregistrer_historique(choix, joueur, 'Gagné' if joueur['cles_gagnees'] else 'Perdu', cles_gagnees)

        resultat = salle_De_Tresor()

        if resultat:
            print("Bien joué courageux avanturiers, vous avez remporté le jeu ! Toutes mes félicitations !!!")
        else:
            print("Quel dommage, quel fin tragique ! Vous avez échoué si près du but... Vous remporterez le jeu une prochaine fois...")

    print(jeu())