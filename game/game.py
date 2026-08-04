import random

import pygame
from pygame import Vector2

from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.systems.upgrade import UpgradeScreen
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
    # STATUS
    paused = False

    # TIMER
    total_time = 0

    # TEXT
    death_text = TextComponent(WIDTH//2, HEIGHT//2, "You have died!", size=50, color=COLORS[14])
    paused_text = TextComponent(WIDTH//2, HEIGHT//2, "Paused", size=50, color=COLORS[5])
    player_text = TextComponent(20,670, f"Player: {username}")
    upgrade_count_text = TextComponent(20, 630, "")
    score_text = TextComponent(20, 590, "")
    time_passed = TextComponent(WIDTH//2, 32, "")

    # BUTTONS
    restart_game = Button(WIDTH//2, HEIGHT*0.7, center=True)

    # OVERLAY
    dark_overlay = pygame.Surface((WIDTH, HEIGHT))
    dark_overlay.set_alpha(160)
    dark_overlay.fill((0, 0, 0))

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

    # UPGRADE SCREEN
    upgrade_screen = UpgradeScreen(player.stats)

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
            if not paused and not upgrade_screen.active:
                # ENTITIES
                entity_manager.handle_event(event)

            if not paused:
                # UPGRADE SCREEN
                upgrade_screen.handle_event(event)

            # DEV TOOLS
            dev_tools.handle_event(event)

            # PAUSE
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and not player.stats.is_dead:
                    paused = not paused


        # -- | UPDATE | --
        if not paused and not upgrade_screen.active:


            # ENTITIES
            entity_manager.update(dt, world_map)

            # MOVING CAMERA
            main_camera.update()

            # STATS
            ui_stats.update(upgrade_screen.needed_xp)
            score_text.set_text(f"Score: {player.stats.total_xp.value}")
            upgrade_count_text.set_text(f"Upgrades: {len(upgrade_screen.applied_upgrades)}")

            total_time += dt
            time_passed.set_text(f"{int(total_time)}")

            # SPAWNING
            spawn_timer -= dt
            if spawn_timer <= 0:
                if len(entity_manager.enemies) < 100:
                    for i in range(1 + min(len(upgrade_screen.applied_upgrades)//2, 40)):
                        x = random.randint(TILE_SIZE, TILE_SIZE * 29)
                        y = random.randint(TILE_SIZE, TILE_SIZE * 29)
                        entity_manager.add_enemy(Enemy(x, y, target=player))
                spawn_timer = 15

        # RESTART BUTTON
        if player.stats.is_dead:
            mouse_pos = Vector2(pygame.mouse.get_pos())
            restart_game.update(mouse_pos)

        if not paused:
            # UPGRADE SCREEN
            mouse_pos = Vector2(pygame.mouse.get_pos())
            upgrade_screen.update(mouse_pos)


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

        # TEXT & OVERLAY
        player_text.draw(screen, static_camera, shadow=True)
        score_text.draw(screen,static_camera, shadow=True)
        upgrade_count_text.draw(screen,static_camera,shadow=True)
        time_passed.draw(screen,static_camera, shadow=True, center=True)

        # DEATH SCREEN
        if player.stats.is_dead:
            screen.blit(dark_overlay, (0,0))
            death_text.draw(screen, static_camera, center=True, shadow=True)
            restart_game.draw(screen)

        # UPGRADE SCREEN
        if upgrade_screen.active:
            screen.blit(dark_overlay, (0,0))
        upgrade_screen.draw(screen, static_camera)

        if paused:
            screen.blit(dark_overlay, (0,0))
            paused_text.draw(screen, static_camera, center=True, shadow=True)

        pygame.display.flip()
    pygame.quit()