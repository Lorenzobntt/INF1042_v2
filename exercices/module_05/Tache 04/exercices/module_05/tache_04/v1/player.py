import pygame
from settings import WIDTH, HEIGHT, BLUE, PLAYER_SIZE, SPEED


class Player:
    def __init__(self):
        self.rect = pygame.Rect(50, 50, PLAYER_SIZE, PLAYER_SIZE)

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= SPEED
        if keys[pygame.K_RIGHT]:
            self.rect.x += SPEED
        if keys[pygame.K_UP]:
            self.rect.y -= SPEED
        if keys[pygame.K_DOWN]:
            self.rect.y += SPEED

        # Le joueur reste dans la fenetre.
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)
