import pygame
from settings import WIDTH, BLACK


class Projectile(pygame.sprite.Sprite):
    def __init__(self, player):
        super().__init__()
        self.image = pygame.Surface((12, 4))
        self.image.fill(BLACK)
        if player.direction == 1:
            self.rect = self.image.get_rect(midleft=player.rect.midright)
        else:
            self.rect = self.image.get_rect(midright=player.rect.midleft)
        self.x = float(self.rect.x)
        self.speed = 600 * player.direction

    def update(self, dt):
        self.x += self.speed * dt
        self.rect.x = round(self.x)

        # Suppression du projectile hors de l'ecran
        if self.rect.left > WIDTH or self.rect.right < 0:
            self.kill()
