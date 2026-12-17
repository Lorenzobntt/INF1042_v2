import pygame
from settings import WIDTH, BLUE, PLAYER_SIZE, SPEED, GRAVITY, JUMP_SPEED, FLOOR_Y


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((PLAYER_SIZE, PLAYER_SIZE))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect(bottomleft=(50, FLOOR_Y))
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)
        self.velocity_y = 0
        self.on_ground = True
        self.lives = 3
        self.direction = 1
        self.invincible = False
        self.invincible_timer = 0

    def jump(self):
        if self.on_ground:
            self.velocity_y = -JUMP_SPEED
            self.on_ground = False

    def move(self, keys, dt):
        if keys[pygame.K_LEFT]:
            self.x -= SPEED * dt
            self.direction = -1
        if keys[pygame.K_RIGHT]:
            self.x += SPEED * dt
            self.direction = 1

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

        # Invincibilite temporaire apres un choc
        if self.invincible:
            self.invincible_timer -= dt
            if self.invincible_timer <= 0:
                self.invincible = False

    def draw(self, screen):
        # Le joueur clignote apres un choc
        if not self.invincible or int(self.invincible_timer * 10) % 2 == 0:
            screen.blit(self.image, self.rect)
