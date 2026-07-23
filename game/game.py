import random

import pygame

from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.tools.dev_tools import DevTools
from game.entities.enemy import Enemy
from utils import *
from game.entities.player import Player

def start_game(username, dev=False):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    running = True

    death_text = TextComponent(WIDTH//2, HEIGHT//2, "You have died!", size=50, color="darkred")
    player_text = TextComponent(20,670, f"Player: {username}")

    player = Player()
    ui_stats = StatsTrackerComponent(player.stats)

    enemies = []
    for i in range(5):
        x = random.randint(0, 500)
        y = random.randint(0, 500)
        enemies.append(Enemy(x,y, target=player))

    resource_drops = []

    dev_tools = DevTools(enemies, player, enabled=dev)

    while running:
        time = clock.tick(FPS)
        dt = time / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            player.handle_event(event, enemies)
            dev_tools.handle_event(event)

        screen.fill("black")

        player.update(dt)
        player.draw(screen)

        for resource in resource_drops[:]:
            resource.update(player)
            resource.draw(screen)

            if resource.expired:
                resource_drops.remove(resource)

        for enemy in enemies[:]:
            enemy.update()
            enemy.draw(screen)

            if enemy.stats.death_timer <= 0:
                resource_drops.extend(enemy.drop_resources())
                enemies.remove(enemy)

        ui_stats.update()
        ui_stats.draw(screen)

        player_text.draw(screen)

        if player.stats.is_dead:
            death_text.draw(screen,center=True)


        # screen.blit(text_surface, (20,670))

        pygame.display.flip()


    pygame.quit()