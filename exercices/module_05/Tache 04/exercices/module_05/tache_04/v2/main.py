import pygame
from settings import WIDTH, HEIGHT, FPS, WHITE, YELLOW, BLACK, RED, COIN_SIZE, FLOOR_Y
from player import Player


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((12, 4))
        self.image.fill(BLACK)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.x = float(x)
        self.speed = 600

    def update(self, dt):
        self.x += self.speed * dt
        self.rect.x = round(self.x)
        if self.rect.left > WIDTH:
            self.kill()


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, min_x, max_x):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.image.fill(RED)
        self.rect = self.image.get_rect(topleft=(x, FLOOR_Y - 30))
        self.x = float(x)
        self.speed = 100
        self.min_x = min_x
        self.max_x = max_x

    def update(self, dt):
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


class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((COIN_SIZE, COIN_SIZE))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect(topleft=(x, y))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mon jeu - Version 2")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    player = Player()

    projectiles = pygame.sprite.Group()
    enemies = pygame.sprite.Group(
        Enemy(250, 210, 390),
        Enemy(470, 410, 590)
    )
    coins = pygame.sprite.Group(
        Coin(150, FLOOR_Y - COIN_SIZE),
        Coin(300, FLOOR_Y - 110),
        Coin(520, FLOOR_Y - COIN_SIZE)
    )

    score = 0
    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        # 1. Evenements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and player.lives > 0:
                if event.key == pygame.K_UP:
                    player.jump()
                if event.key == pygame.K_SPACE:
                    projectiles.add(Projectile(player.rect.right, player.rect.centery))

        # 2. Deplacement et collisions
        if player.lives > 0:
            keys = pygame.key.get_pressed()
            player.move(keys, dt)
            projectiles.update(dt)
            enemies.update(dt)

            pygame.sprite.groupcollide(projectiles, enemies, True, True)

            if pygame.sprite.spritecollide(player, enemies, False) and not player.invincible:
                player.lives -= 1
                player.invincible = True
                player.invincible_timer = 2

            hits = pygame.sprite.spritecollide(player, coins, True)
            for coin in hits:
                score += 10

        # 3. Affichage
        screen.fill(WHITE)
        pygame.draw.line(screen, BLACK, (0, FLOOR_Y), (WIDTH, FLOOR_Y), 2)
        player.draw(screen)
        coins.draw(screen)
        enemies.draw(screen)
        projectiles.draw(screen)

        message = font.render(f"Score : {score}   Vies : {player.lives}", True, BLACK)
        screen.blit(message, (10, 10))

        if player.lives == 0:
            message = font.render("Perdu !", True, BLACK)
            screen.blit(message, (250, 55))
        elif len(coins) == 0:
            message = font.render("Bravo !", True, BLACK)
            screen.blit(message, (250, 55))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
