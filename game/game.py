import pygame
from utils import *

def start_game(username):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    running = True

    font = pygame.font.SysFont("Arial", 30, bold=True)
    text_surface = font.render(f"Player: {username}", True, "white")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        screen.blit(text_surface, (20,20))

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()