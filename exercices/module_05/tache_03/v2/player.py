import pygame
from settings import WIDTH, HEIGHT, BLUE, PLAYER_SIZE, SPEED


class Player:
    def __init__(self):
        self.x = 50.0
        self.y = 50.0
        self.rect = pygame.Rect(50, 50, PLAYER_SIZE, PLAYER_SIZE)

    def move(self, keys, dt):
        distance = SPEED * dt

        if keys[pygame.K_LEFT]:
            self.x -= distance
        if keys[pygame.K_RIGHT]:
            self.x += distance
        if keys[pygame.K_UP]:
            self.y -= distance
        if keys[pygame.K_DOWN]:
            self.y += distance

        # Le joueur reste dans la fenetre.
        self.x = max(0, min(self.x, WIDTH - PLAYER_SIZE))
        self.y = max(0, min(self.y, HEIGHT - PLAYER_SIZE))

        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
