# Mon premier jeu Pygame

- V1 : déplacer le carré bleu avec les quatre flèches du clavier.
- V2 : déplacer le carré bleu, sauter, tirer, éviter les ennemis et ramasser les carrés jaunes.

## Lancer le jeu

Installer Pygame 2.6.1 avec Python 3.13 ou une version antérieure compatible :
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

## Commandes de la V2

- Flèches gauche et droite : déplacement.
- Flèche haut : saut.
- Espace : projectile.

Ramasser les trois carrés jaunes (10 points chacun) et éviter les ennemis rouges.
Le joueur possède trois vies et devient invincible pendant deux secondes après un impact.

## Les fichiers

- settings.py : réglages.
- player.py : classe Player, déplacement, gravité et invincibilité.
- main.py : classes Projectile, Enemy et Coin, fenêtre, boucle de jeu et collisions.
