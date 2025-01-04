1.Présentation générale

-Titre du Projet: FORT BOYARD SIMULATOR

-Contributeur:
  -Antoine EGNODOU
  
  -Maxime CHANG

-Description:
Nous avons créé les fonctions donnés, c'est à dire toutes les épreuves, puis ensuite nous avons créé un mini-jeu sur pycharm 

-Fonctionnalités principales:

pip : Pyscroll, pygame, pytmx
import json
import random

-Technologie Utilisées:

pyCharm, youtube, python

-Installation:

Pour cloner le dépot GIT il faut aller tout en haut a gauche sur pycharm, puis appuyer sur "Clone Repository", puis mettre l'url


-Utilisation :

Il faut juste lancer le programme dans le main 
print(nom_fonction)
if __name__ == '__main__':
  nom_fonction

2.Documentation Technique

-Algorithme du jeu:

Tout d'abord nous avons du faire "l'épreuve mathématique":

  -Nous avons fait tout d'abord la première fonction donnée c'est à dire la fonction factorielle
  Le joueur devait calculer une factorielle si il trouvait la réponse il obtenait une clé 
   Propose une épreuve où le joueur doit calculer la factorielle d'un nombre aléatoire.
  
  -Ensuite nous avons fait la fonction epreuve_math_equation :
  Le joueur devait résoudre le calcul donner pour avoir une clé 
   Propose une épreuve où le joueur doit résoudre une équation linéaire.

  -Par la suite nous avons eu la fonction si le chiffre est un nombre premier 
  Le joueur devait trouver un nombre premier le plus proche pour obtenir une clé 
  Trouve le nombre premier le plus proche de n.

  -Pour finir nous avons eu a faire l'épreuve_roullette_mathématique
  Le joueur devait faire sois une addition soustraction ou une multiplication et la réussir pour avoir une clé 
  Propose une épreuve où le joueur doit combiner une liste de nombres en utilisant une opération mathématique (addition, soustraction, ou multiplication).

  Nous avons du utiliser la fonction random 
  Qui nous trouvait des chiffres aléatoire

Par la suite, nous avons réalisé « l'épreuve hasard ».
  Pour la compétition du Bonneteau :
    On mélange les gobelets.
    Le joueur tente deux fois de déterminer sous quel gobelet se situe la clé.
    L'épreuve Bonneteau : Il s'agit d'une partie de Bonneteau dans laquelle le joueur est chargé de déterminer sous quel gobelet se situe la clé.
  Pour l'examen Décharge de dés :
    Chacun lance deux dés, tant le joueur que le maître du jeu.
    On réalise soit par le joueur, soit par le maître du jeu pour obtenir un 6.
    La partie de lancer des dés entre le joueur et le maître du jeu est simulée par l'épreuve des dés.


Ensuite, il y avait l'épreuve de logique :
  
  Jeu des bâtonnets : On doit disposer de 20 bâtonnets pour y jouer.
Les participants prennent à tour de rôle entre 1 et 3 bâtonnets.
Le jeu se poursuit jusqu'à ce qu'il ne reste plus de bâtonnets.
Le participant qui prend le dernier bâton perd.

Morpion (Tic-Tac-Toe) :
Il est nécessaire de concevoir une matrice de 3x3.
Les participants se relaient pour placer leur marque (« X » ou « O ») dans une case disponible.
Contrôler après chaque mouvement si un joueur a remporté la partie ou si le plateau est comblé.
La partie prend fin dès qu'un joueur gagne ou en cas d'égalité.

Puis, il y avait l'épreuve du père Fouras. 
Nous avons dû importer le fichier json contenant les énigmes pour que le code fonctionne, en utilisant le PDF comme référence. 


Cette épreuve gère le déroulement complet du jeu, depuis le chargement d'une énigme jusqu'à la gestion des essais et l'affichage des résultats.
si le joueur trouve la bonne réponse le code s'arrete et le joueur obtient une clé 

Nous avons eu beaucoup de mal a faire utiliser le ficher json car c'était notre première fois 

Pour finir avec l'épreuve final: 
Nous devions faire la meme chose mais ce code la nous avons eu plus de difficulté que prévu car le début pour charger le fichier json et meme d'utiliser ces attributs nous avons eu beaucoup de mal 
Mais avec perseverance et avec l'aide de mon coéquipier nous avons réussi a le faire 


3.Journal de Bord 
Tout d'abord nous nous sommes répartis les premières fonction comme l'épreuve mathématiques et une autre personne faisait l'épreuve hasard 
Ensuite suite au dépot intermédiaire nous nous somme répartis plus de tache pendant ces vacances la 
il y avait une personne qui faisait l'épreuve pere fouras/ l'epreuve final / "mini_jeu_video"
et une autre epreuve logique/fonction utile et le main /"mini_jeu_vidéo"


    



