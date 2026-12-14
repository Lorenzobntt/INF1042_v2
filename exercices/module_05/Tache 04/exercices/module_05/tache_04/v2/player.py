import pygame
from settings import WIDTH, BLUE, PLAYER_SIZE, SPEED, GRAVITY, JUMP_SPEED, FLOOR_Y


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.x = 50.0
        self.y = float(FLOOR_Y - PLAYER_SIZE)
        self.rect = pygame.Rect(50, int(self.y), PLAYER_SIZE, PLAYER_SIZE)
        self.velocity_y = 0
        self.on_ground = True
        self.lives = 3
        self.invincible = False
        self.invincible_timer = 0

    def jump(self):
        if self.on_ground:
            self.velocity_y = -JUMP_SPEED
            self.on_ground = False

    def move(self, keys, dt):
        if keys[pygame.K_LEFT]:
            self.x -= SPEED * dt
        if keys[pygame.K_RIGHT]:
            self.x += SPEED * dt

        self.x = max(0, min(self.x, WIDTH - PLAYER_SIZE))
        self.rect.x = round(self.x)

        # Gravite et saut
        self.velocity_y += GRAVITY * dt
        self.y += self.velocity_y * dt
        self.rect.y = round(self.y)

        if self.rect.bottom >= FLOOR_Y:
            self.rect.bottom = FLOOR_Y
            self.y = float(self.rect.y)
            self.velocity_y = 0
            self.on_ground = True

        # Invincibilite temporaire
        if self.invincible:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.invincible = False

    def draw(self, screen):
        # Clignotement pendant l'invincibilite
        if not self.invincible or int(self.invincible_timer * 10) % 2 == 0:
            pygame.draw.rect(screen, BLUE, self.rect)
