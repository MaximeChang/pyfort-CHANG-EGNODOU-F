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

Ensuite nous avons fait "l'épreuve hasard"
  Pour l'épreuve du Bonneteau :
    Les gobelets sont mélangés.
    Le joueur a deux tentatives pour deviner sous quel gobelet se trouve la clé.
    l'épreuve Bonneteau : Simule une partie de Bonneteau où le joueur doit deviner sous quel gobelet se trouve la clé.
  Pour l'épreuve Lance des dés :
    Le joueur et le maître du jeu lancent chacun deux dés.
    Trois essais sont effectués pour obtenir un 6, soit par le joueur, soit par le maître du jeu.
    l'épreuve des dés: Simule une partie de lancer de dés entre le joueur et le maître du jeu.

  Par la suite il y avait l'épreuve logique:
  
  Jeu des Bâtonnets  :
il y faut avoir 20 batonnets
Les joueurs jouent alternativement, retirant entre 1 et 3 bâtonnets.
Le jeu continue jusqu'à ce qu'il n'y ait plus de bâtonnets.
Le joueur qui retire le dernier bâtonnet perd.

Morpion (Tic-Tac-Toe) :
Il faut créer une grille de 3x3
Les joueurs jouent alternativement, en plaçant leur symbole ("X" ou "O") sur une case libre.
Vérifier après chaque coup si l'un des joueurs a gagné ou si la grille est pleine.
Le jeu s'arrête lorsqu'il y a un gagnant ou un match nul.

Ensuite il y avait l'épreuve père fouras 
Nous avons du charger le fichier json avec les énigmes pour que le code marche avec l'aide du pdf 
Gère le déroulement complet du jeu, depuis le chargement d'une énigme jusqu'à la gestion des essais et l'affichage des résultats.
si le joueur trouve la bonne réponse le code s'arrete et le joueur obtient une clé 

Nous avons eu beaucoup de mal a faire utiliser le ficher json car c'était notre première fois 

Pour finir avec l'épreuve final: 
Nous devions faire la meme chose mais ce code la nous avons eu plus de difficulté que prévu car le début pour charger le fichier json et meme d'utiliser ces attributs nous avons eu beaucoup de mal 
Mais avec per severance et avec l'aide de mon coéquipier nous avons réussi a le faire 


3.Journal de Bord 
Tout d'abord nous nous sommes répartis les premières fonction comme l'épreuve mathématiques et une autre personne faisait l'épreuve hasard 
Ensuite suite au dépot intermédiaire nous nous somme répartis plus de tache pendant ces vacances la 
il y avait une personne qui faisait l'épreuve pere fouras/ l'epreuve final / "mini_jeu_video"
et une autre epreuve logique/fonction utile et le main /"mini_jeu_vidéo"


    



