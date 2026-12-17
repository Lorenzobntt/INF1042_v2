# Mission Pièces – Projet final Pygame

Ce jeu est la suite de la version 2 de mon jeu : un carré bleu doit ramasser les pièces jaunes et éliminer les ennemis rouges.

## Lancer le jeu

Avec Python 3.13 et Pygame 2.6.1, depuis la racine du dépôt :

```bash
python -m pip install pygame==2.6.1
python exercices/module_05/tache_05/main.py
```

## Commandes

- Entrée : commencer, passer au niveau 2 ou rejouer.
- Flèches gauche et droite : déplacer le joueur.
- Flèche haut : sauter.
- Espace : tirer dans la direction du déplacement.
- Échap : quitter.

## Règles

- Le joueur commence avec 3 vies.
- Une pièce ramassée ou un ennemi éliminé rapporte 10 points.
- Un contact avec un ennemi fait perdre une vie. Le joueur est invincible pendant 2 secondes.
- Le niveau 1 contient 3 pièces et 2 ennemis.
- Le niveau 2 contient 4 pièces et 3 ennemis plus rapides.
- Pour terminer chaque niveau, il faut ramasser toutes les pièces et éliminer tous les ennemis.
- Les vies et le score sont conservés au niveau 2.
- La victoire donne 120 points au total.
- À 0 vie, la partie est perdue. Entrée permet de recommencer à zéro.

## Fichiers

- main.py : boucle principale, événements, collisions, niveaux et écrans.
- settings.py : constantes et réglages.
- player.py : classe Player (déplacement, saut, vies).
- enemy.py : classe Enemy (déplacement).
- projectile.py : classe Projectile (tir).
- coin.py : classe Coin (pièces).
- requirements.txt : version de Pygame.

## Vérifications à réaliser avant la remise

- Jouer une partie complète et atteindre le niveau 2.
- Ramasser des pièces, éliminer des ennemis et vérifier les points.
- Toucher un ennemi et vérifier la perte de vie.
- Gagner puis rejouer.
- Perdre les 3 vies puis rejouer.
