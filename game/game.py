import pygame

from game.entities.enemy import Enemy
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
    enemy = Enemy()

    while running:
        time = clock.tick(FPS)
        dt = time / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            player.handle_event(event)

        screen.fill("black")

        player.update(dt)
        player.draw(screen)

        enemy.update()
        enemy.draw(screen)


        screen.blit(text_surface, (20,20))

        pygame.display.flip()


    pygame.quit()