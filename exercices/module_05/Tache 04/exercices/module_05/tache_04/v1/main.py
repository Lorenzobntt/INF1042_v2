import pygame
from settings import WIDTH, HEIGHT, FPS, WHITE
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mon jeu - Version 1")
    clock = pygame.time.Clock()
    player = Player()

    running = True
    while running:
        # 1. Evenements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # 2. Deplacement
        keys = pygame.key.get_pressed()
        player.move(keys)

        # 3. Affichage
        screen.fill(WHITE)
        player.draw(screen)
        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
