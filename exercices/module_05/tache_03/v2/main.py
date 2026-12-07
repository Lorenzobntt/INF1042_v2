import pygame
from settings import WIDTH, HEIGHT, FPS, WHITE, YELLOW, BLACK, COIN_SIZE
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mon jeu - Version 2")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    player = Player()

    coin = pygame.Rect(450, 280, COIN_SIZE, COIN_SIZE)
    collected = False

    running = True
    while running:
        # Temps ecoule depuis la derniere image, en secondes.
        dt = clock.tick(FPS) / 1000

        # 1. Evenements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # 2. Deplacement et collision
        keys = pygame.key.get_pressed()
        player.move(keys, dt)

        if player.rect.colliderect(coin):
            collected = True

        # 3. Affichage
        screen.fill(WHITE)
        player.draw(screen)

        if not collected:
            pygame.draw.rect(screen, YELLOW, coin)
        else:
            message = font.render("Bravo !", True, BLACK)
            screen.blit(message, (250, 15))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
