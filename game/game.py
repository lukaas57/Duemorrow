import random

import pygame
from pygame import Vector2

from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from game.overlays.game_state_screen import DeathScreen, PauseScreen
from game.overlays.main_menu import MainMenu
from game.overlays.overlay import MainOverlay
from game.systems.day import DaySummary
from game.systems.upgrade import UpgradeScreen
from game.tools.camera import Camera
from game.tools.cursor import Cursor
from game.tools.dev_tools import DevTools
from game.tools.entity_manager import EntityManager
from game.tools.tile_manager import TileMap
from utils import *
from game.entities.player import Player

class Game:
    def __init__(self, username: str, dev=False):
        # -- | PYGAME SETUP | --
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        self.fullscreen = False
        self.username = username
        print(username)
        self.dev = dev
        pygame.display.set_caption("Duemorrow")
        pygame.display.set_icon(
            pygame.transform.scale(
                pygame.image.load(
                    "game/assets/textures/entities/zombie.png").convert_alpha(),
                (TILE_SIZE, TILE_SIZE)
            )
        )

        # -- | MAIN MENU | --
        self.main_menu = MainMenu()
        self.main_menu.buttons[-1].set_on_click(self.quit_game)
        self.main_menu.buttons[0].set_on_click(self.play)

        # -- | GAME STATE | --
        self.total_time = 270

        # -- | ASSETS & UI | --
        # CURSOR
        self.cursor = Cursor()

        # OVERLAY
        self.main_overlay = None
        self.pause_screen = None
        self.death_screen = None

        # MAP
        self.world_map = TileMap("game/assets/maps/tileset.png", "game/assets/maps/forest_layer1.csv",
                            "game/assets/maps/forest_layer2.csv")

        # -- | GAME OBJECTS | --
        # ENTITIES
        self.player = None
        self.entity_manager = None

        # CAMERAS
        self.main_camera = None
        self.static_camera = Camera()

        # DEV TOOLS
        self.dev_tools = None

        # UPGRADE SCREEN
        self.upgrade_screen = None

        # DAY SUMMARY
        self.day_summary = None

        # SPAWN TIMER
        self.spawn_timer = 1


    def restart(self):
        self.player = Player(x=len(self.world_map.map_layer1)*TILE_SIZE//2,y=len(self.world_map.map_layer1)*TILE_SIZE//2)
        self.entity_manager = EntityManager(self.player, self.world_map)
        self.entity_manager.set_obstacles(self.world_map.get_obstacles())
        self.entity_manager.map_size = (len(self.world_map.map_layer1[0])-1, len(self.world_map.map_layer1)-1)

        self.death_screen = DeathScreen(self.player)
        self.pause_screen = PauseScreen(self.player, self.main_menu)

        self.death_screen.restart_button.set_on_click(self.restart)
        self.death_screen.quit_to_menu_button.set_on_click(self.quit_to_main_menu)
        self.pause_screen.restart_button.set_on_click(self.restart)
        self.pause_screen.quit_to_menu_button.set_on_click(self.quit_to_main_menu)

        self.main_camera = Camera(self.player.transform)

        self.dev_tools = DevTools(self.entity_manager, self.entity_manager.player, self.main_camera, enabled=self.dev)

        self.upgrade_screen = UpgradeScreen(self.player.stats)

        self.day_summary = DaySummary(self.player, self.death_screen.restart_button)
        self.day_summary.next_day_button.set_on_click(self.next_day)
        self.player.stats.set_day_summary(self.day_summary)

        self.main_overlay = MainOverlay(self.player, self.day_summary)

        self.spawn_timer = 1

        self.total_time = 0


    def next_day(self):
        self.day_summary.next_day()

        self.spawn_timer = 1

        self.total_time = 0

        self.player.transform.position = Vector2(len(self.world_map.map_layer1)*TILE_SIZE//2,len(self.world_map.map_layer1)*TILE_SIZE//2)
        self.player.stats.restore_hp()

        self.entity_manager.enemies = []
        self.entity_manager.resource_drops = []

    def run(self):
        while self.running:
            frame_ms = self.clock.tick(FPS)
            dt = frame_ms / 1000.0

            self.handle_event()
            self.update(dt)
            self.draw()

            pygame.display.flip()
        pygame.quit()

    def quit_game(self):
        self.running = False

    def quit_to_main_menu(self):
        self.main_menu.active = True
        self.pause_screen.active = False

    def play(self):
        self.main_menu.active = False
        if not self.player or self.player.stats.is_dead:
            self.restart()

    def handle_event(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            # MAIN MENU
            if self.main_menu.active:
                self.main_menu.handle_event(event)
                if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                    self.fullscreen = not self.fullscreen
                    self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) if self.fullscreen else pygame.display.set_mode((WIDTH, HEIGHT))
                continue

            # FULLSCREEN
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F11:
                    self.fullscreen = not self.fullscreen
                    self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN) \
                        if self.fullscreen else pygame.display.set_mode((WIDTH, HEIGHT))

            self.pause_screen.handle_event(event)
            if self.pause_screen.active:
                continue

            # DEATH SCREEN
            if self.death_screen.active:
                self.death_screen.handle_event(event)
                continue

            # UPGRADE SCREEN
            if self.upgrade_screen.active:
                self.upgrade_screen.handle_event(event)
                continue

            # DAY SUMMARY & GAMEPLAY
            self.day_summary.handle_event(event)
            if self.day_summary.active:
                continue

            self.entity_manager.handle_event(event)

            if self.dev_tools:
                self.dev_tools.handle_event(event)


    def update(self, dt):
        mouse_pos = Vector2(pygame.mouse.get_pos())

        self.cursor.update()

        self.main_menu.update(mouse_pos, dt)
        if self.main_menu.active:
            return

        self.death_screen.update(mouse_pos)
        if self.death_screen.active:
            return

        if self.pause_screen.active:
            self.pause_screen.update(mouse_pos)
            return

        self.main_overlay.update(len(self.upgrade_screen.applied_upgrades), self.total_time, self.upgrade_screen.needed_xp)
        self.upgrade_screen.update(mouse_pos)
        if self.upgrade_screen.active:
            return

        self.day_summary.update(self.total_time, mouse_pos)

        if self.day_summary.active:
            return

        self.total_time += dt

        self.entity_manager.update(dt, self.world_map)
        self.main_camera.update(self.screen)

        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            if len(self.entity_manager.enemies) < 100:
                scaler = max(self.day_summary.day * 2, len(self.upgrade_screen.applied_upgrades)//2)
                for i in range(self.day_summary.day + min(scaler, 40)):
                    if i == 5:
                        self.entity_manager.add_enemy("giant zombie")
                    if i == 8:
                        self.entity_manager.add_enemy("flesh")
                    else:
                        self.entity_manager.add_enemy("zombie")
            self.spawn_timer = 15.0

    def draw(self):
        # BACKGROUND
        self.screen.fill(COLORS[5])

        # MAIN MENU
        if self.main_menu.active:
            self.main_menu.draw(self.static_camera, self.screen)
        else:
            # WORLD 1ST LAYER
            self.world_map.draw_layer(self.world_map.map_layer1, self.screen, self.main_camera)

            # ENTITIES
            self.entity_manager.draw(self.screen, self.main_camera)

            # UI BARS
            self.entity_manager.draw_ui(self.screen, self.main_camera)

            # OVERLAY
            self.main_overlay.draw(self.screen, self.static_camera)

            if self.player:

                # DAY SUMMARY
                self.day_summary.draw(self.screen, self.static_camera)

                # DEATH SCREEN
                self.death_screen.draw(self.screen, self.static_camera)

                # UPGRADE SCREEN
                self.upgrade_screen.draw(self.screen, self.static_camera)

                # PAUSE SCREEN
                self.pause_screen.draw(self.screen, self.static_camera)

        self.cursor.draw(self.screen, self.static_camera)