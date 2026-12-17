# Présentation orale – Mission Pièces

## 1. Présenter le jeu

Bonjour, aujourd'hui je vais vous présenter mon jeu Mission Pièces, réalisé avec Python et Pygame.

Le but est de ramasser les pièces jaunes et d'éliminer les ennemis rouges. Le carré bleu est le joueur. Il possède trois vies et gagne dix points pour chaque pièce ou ennemi éliminé.

## 2. Faire la démonstration

Je lance le jeu et j'appuie sur Entrée. Je me déplace avec les flèches, je saute avec la flèche du haut et je tire avec Espace. Si je touche un ennemi, je perds une vie. Une fois tous les objets ramassés et les ennemis éliminés, je passe au deuxième niveau. Les ennemis sont plus nombreux et plus rapides.

## 3. Expliquer le code

J'ai séparé le code en plusieurs fichiers. Dans main.py, je gère la boucle principale, les collisions, le score et les niveaux. Dans settings.py, je retrouve les réglages. Player, Enemy, Projectile et Coin sont des classes qui héritent de pygame.sprite.Sprite. Chaque objet possède une position et une image.

## 4. Expliquer l'aide de l'IA

J'ai utilisé mon ancien projet comme base et l'IA m'a aidé à organiser le code, à ajouter les deux niveaux, les écrans et les collisions. Je dois bien comprendre chaque fichier et vérifier personnellement le fonctionnement du jeu.

Merci.
