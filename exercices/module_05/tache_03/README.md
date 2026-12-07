# Mon premier jeu Pygame

- V1 : déplacer le carré bleu avec les quatre flèches du clavier.
- V2 : déplacer le carré bleu jusqu'au carré jaune pour le ramasser.
  Le message Bravo ! apparaît.

## Lancer le jeu

Utiliser Python 3.13 ou une version antérieure compatible avec Pygame.

Installer Pygame :
```
python -m pip install pygame==2.6.1
```

Depuis la racine du dépôt, lancer la version 1 :
```
python exercices/module_05/tache_03/v1/main.py
```

Ou la version 2 :
```
python exercices/module_05/tache_03/v2/main.py
```

## Les fichiers

- settings.py : tailles, couleurs, FPS et vitesse.
- player.py : classe Player, déplacement et dessin.
- main.py : fenêtre, boucle de jeu, événements et affichage.

Dans la V1, le joueur avance de 4 pixels à chaque image (60 FPS maximum).
Dans la V2, dt est le temps écoulé entre deux images, en secondes.
La distance parcourue est la vitesse multipliée par dt.
colliderect() vérifie si les deux carrés se touchent.
