import random

import pygame

from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.tools.camera import Camera
from game.tools.dev_tools import DevTools
from game.entities.enemy import Enemy
from game.tools.tile_manager import TileMap
from utils import *
from game.entities.player import Player

def start_game(username, dev=False):
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    running = True

    death_text = TextComponent(WIDTH//2, HEIGHT//2, "You have died!", size=50, color=COLORS[14])
    player_text = TextComponent(20,670, f"Player: {username}")

    world_map = TileMap("game/assets/maps/tileset.png", "game/assets/maps/forest_layer1.csv", "game/assets/maps/forest_layer2.csv")

    player = Player()
    ui_stats = StatsTrackerComponent(player.stats)

    enemies = []
    for i in range(5):
        x = random.randint(0, 500)
        y = random.randint(0, 500)
        enemies.append(Enemy(x,y, target=player))

    resource_drops = []

    main_camera = Camera(player.transform)
    ui_camera = Camera()
    dev_tools = DevTools(enemies, player, main_camera, enabled=dev)

    while running:
        time = clock.tick(FPS)
        dt = time / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            player.handle_event(event, enemies)
            dev_tools.handle_event(event)

        screen.fill(COLORS[5])
        world_map.draw(screen, main_camera)

        player.update(dt, tilemap=world_map)
        main_camera.update()

        player.draw(screen, main_camera)

        for resource in resource_drops[:]:
            resource.update(player)
            resource.draw(screen, main_camera)

            if resource.expired:
                resource_drops.remove(resource)

        for enemy in enemies[:]:
            enemy.update(enemies)
            enemy.draw(screen, main_camera)


            if enemy.stats.death_timer <= 0:
                resource_drops.extend(enemy.drop_resources())
                enemies.remove(enemy)

        for enemy in enemies[:]:
            enemy.draw_ui(screen, main_camera)

        player.draw_ui(screen, main_camera)

        ui_stats.update()
        ui_stats.draw(screen, ui_camera)

        player_text.draw(screen, ui_camera, shadow=True)

        if player.stats.is_dead:
            death_text.draw(screen, ui_camera, center=True, shadow=True)


        pygame.display.flip()


    pygame.quit()