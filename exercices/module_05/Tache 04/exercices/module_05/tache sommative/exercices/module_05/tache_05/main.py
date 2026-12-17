import pygame
from settings import WIDTH, HEIGHT, FPS, WHITE, BLACK, GREEN, GRAY, COIN_SIZE, FLOOR_Y
from player import Player
from enemy import Enemy
from projectile import Projectile
from coin import Coin


def create_level(level):
    # Le niveau 2 contient plus d'objets et des ennemis plus rapides
    if level == 1:
        enemies = pygame.sprite.Group(
            Enemy(250, 210, 390, 100),
            Enemy(470, 410, 590, 100)
        )
        coins = pygame.sprite.Group(
            Coin(150, FLOOR_Y - COIN_SIZE),
            Coin(300, FLOOR_Y - 110),
            Coin(520, FLOOR_Y - COIN_SIZE)
        )
    else:
        enemies = pygame.sprite.Group(
            Enemy(180, 150, 280, 170),
            Enemy(330, 290, 420, 170),
            Enemy(480, 430, 590, 170)
        )
        coins = pygame.sprite.Group(
            Coin(100, FLOOR_Y - COIN_SIZE),
            Coin(240, FLOOR_Y - 115),
            Coin(380, FLOOR_Y - 110),
            Coin(550, FLOOR_Y - COIN_SIZE)
        )
    return enemies, coins


def text_center(screen, font, text, y, color=BLACK):
    message = font.render(text, True, color)
    screen.blit(message, message.get_rect(center=(WIDTH // 2, y)))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mission Pieces")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)
    title_font = pygame.font.Font(None, 52)

    state = "menu"
    level = 1
    score = 0
    player = Player()
    enemies, coins = create_level(level)
    projectiles = pygame.sprite.Group()

    running = True
    while running:
        dt = min(clock.tick(FPS) / 1000, 0.05)

        # 1. Evenements du clavier
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                if event.key == pygame.K_RETURN:
                    if state in ("menu", "victory", "game_over"):
                        score = 0
                        level = 1
                        player = Player()
                        enemies, coins = create_level(level)
                        projectiles.empty()
                        state = "play"
                    elif state == "next_level":
                        lives = player.lives
                        player = Player()
                        player.lives = lives
                        level = 2
                        enemies, coins = create_level(level)
                        projectiles.empty()
                        state = "play"

                if state == "play":
                    if event.key == pygame.K_UP:
                        player.jump()
                    if event.key == pygame.K_SPACE:
                        projectiles.add(Projectile(player))

        # 2. Deplacements et collisions
        if state == "play":
            player.move(pygame.key.get_pressed(), dt)
            enemies.update(dt)
            projectiles.update(dt)

            # Un ennemi elimine donne 10 points
            hits = pygame.sprite.groupcollide(enemies, projectiles, True, True)
            score += len(hits) * 10

            # Un contact avec un ennemi fait perdre une vie
            if pygame.sprite.spritecollide(player, enemies, False) and not player.invincible:
                player.lives -= 1
                player.invincible = True
                player.invincible_timer = 2

            # Une piece ramassee donne 10 points
            collected = pygame.sprite.spritecollide(player, coins, True)
            score += len(collected) * 10

            # Conditions de fin de niveau ou de partie
            if player.lives <= 0:
                state = "game_over"
            elif len(coins) == 0 and len(enemies) == 0:
                if level == 1:
                    state = "next_level"
                else:
                    state = "victory"

        # 3. Affichage
        screen.fill(WHITE)

        if state == "menu":
            text_center(screen, title_font, "MISSION PIECES", 70)
            text_center(screen, font, "Attrape les pieces et elimine les ennemis !", 130)
            text_center(screen, font, "Gauche / Droite : se deplacer", 185)
            text_center(screen, font, "Fleche Haut : sauter", 215)
            text_center(screen, font, "Espace : tirer", 245)
            text_center(screen, font, "ENTREE : commencer", 315, GREEN)
        elif state == "play":
            pygame.draw.rect(screen, GRAY, (0, FLOOR_Y, WIDTH, HEIGHT - FLOOR_Y))
            pygame.draw.line(screen, BLACK, (0, FLOOR_Y), (WIDTH, FLOOR_Y), 2)
            player.draw(screen)
            coins.draw(screen)
            enemies.draw(screen)
            projectiles.draw(screen)
            hud = font.render(f"Score : {score}     Vies : {player.lives}     Niveau : {level}", True, BLACK)
            screen.blit(hud, (10, 10))
        elif state == "next_level":
            text_center(screen, title_font, "NIVEAU 1 TERMINE !", 120, GREEN)
            text_center(screen, font, f"Score : {score}    Vies : {player.lives}", 175)
            text_center(screen, font, "ENTREE : passer au niveau 2", 245)
        elif state == "victory":
            text_center(screen, title_font, "VICTOIRE !", 120, GREEN)
            text_center(screen, font, f"Score final : {score}", 175)
            text_center(screen, font, "ENTREE : rejouer", 245)
        elif state == "game_over":
            text_center(screen, title_font, "GAME OVER", 120)
            text_center(screen, font, f"Score final : {score}", 175)
            text_center(screen, font, "ENTREE : rejouer", 245)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
