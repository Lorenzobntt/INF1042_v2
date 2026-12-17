import pygame
from settings import RED, FLOOR_Y


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, min_x, max_x, speed):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(RED)
        self.rect = self.image.get_rect(topleft=(x, FLOOR_Y - 30))
        self.x = float(x)
        self.speed = speed
        self.min_x = min_x
        self.max_x = max_x

    def update(self, dt):
        # L'ennemi fait des allers-retours dans sa zone
        self.x += self.speed * dt
        self.rect.x = round(self.x)

        if self.rect.left <= self.min_x:
            self.rect.left = self.min_x
            self.x = float(self.rect.x)
            self.speed = abs(self.speed)
        if self.rect.right >= self.max_x:
            self.rect.right = self.max_x
            self.x = float(self.rect.x)
            self.speed = -abs(self.speed)
