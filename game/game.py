import pygame
from utils import *
from game.entities.player import Player

def start_game(username):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    running = True

    font = pygame.font.Font(resource_path("game/assets/fonts/PressStart2P.ttf"), 30)
    text_surface = font.render(f"Player: {username}", False, "white")

    player = Player()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        screen.blit(text_surface, (20,20))

        player.update()
        player.draw(screen)

        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()