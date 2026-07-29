import random

import pygame

from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.tools.camera import Camera
from game.tools.dev_tools import DevTools
from game.entities.enemy import Enemy
from game.tools.entity_manager import EntityManager
from game.tools.tile_manager import TileMap
from utils import *
from game.entities.player import Player

def start_game(username, dev=False):
    # -- | PYGAME SETUP | --
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    running = True


    # -- | GAME OBJECTS | --
    # TEXT
    death_text = TextComponent(WIDTH//2, HEIGHT//2, "You have died!", size=50, color=COLORS[14])
    player_text = TextComponent(20,670, f"Player: {username}")

    # MAP
    world_map = TileMap("game/assets/maps/tileset.png", "game/assets/maps/forest_layer1.csv", "game/assets/maps/forest_layer2.csv")

    # ENTITIES
    player = Player()
    entity_manager = EntityManager(player)
    entity_manager.set_obstacles(world_map.get_obstacles())

    # CAMERAS
    main_camera = Camera(player.transform)
    static_camera = Camera()

    # STATS
    ui_stats = StatsTrackerComponent(player.stats)

    # DEV TOOLS
    dev_tools = DevTools(entity_manager.enemies, entity_manager.player, main_camera, enabled=dev)


    # -- | BEFORE GAME SETUP | --
    # for i in range(5):
    #     x = random.randint(TILE_SIZE, TILE_SIZE * 29)
    #     y = random.randint(TILE_SIZE, TILE_SIZE * 29)
    #     entity_manager.add_enemy(Enemy(x,y, target=player))

    # SPAWN TIMER
    spawn_timer = 1


    # -- | GAME LOOP | --
    while running:
        time = clock.tick(FPS)
        dt = time / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # -- | HANDLE EVENT | --
            # ENTITIES
            entity_manager.handle_event(event)

            # DEV TOOLS
            dev_tools.handle_event(event)


        # -- | UPDATE | --
        # ENTITIES
        entity_manager.update(dt, world_map)

        # MOVING CAMERA
        main_camera.update()

        # STATS
        ui_stats.update()

        # SPAWNING
        spawn_timer -= dt
        if spawn_timer <= 0:
            x = random.randint(TILE_SIZE, TILE_SIZE * 29)
            y = random.randint(TILE_SIZE, TILE_SIZE * 29)
            entity_manager.add_enemy(Enemy(x, y, target=player))
            spawn_timer = 10



        # -- | DRAW | --
        # BACKGROUND
        screen.fill(COLORS[5])

        # WORLD 1ST LAYER
        world_map.draw_layer(world_map.map_layer1, screen, main_camera)

        # ENTITIES
        entity_manager.draw(screen, main_camera)

        # UI BARS
        entity_manager.draw_ui(screen, main_camera)

        # OVERLAY
        ui_stats.draw(screen, static_camera)

        # TEXT
        player_text.draw(screen, static_camera, shadow=True)
        if player.stats.is_dead:
            death_text.draw(screen, static_camera, center=True, shadow=True)


        pygame.display.flip()
    pygame.quit()