import pygame
from pygame import Vector2

from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from utils import COLORS, TILE_SIZE


class GameStateScreen:
    def __init__(self, text="SCREEN TEXT", color=COLORS[4]):
        self.active = False

        self.last_screen_size = (0, 0)

        self.dark_overlay = pygame.Surface((0, 0))
        self.dark_overlay.set_alpha(160)
        self.dark_overlay.fill((0, 0, 0))

        self.title = TextComponent(0,0, text, size=50, color=color)

        self.restart_button = Button(0, 0, height=TILE_SIZE * 0.7, width=3 * TILE_SIZE, center=True, text="Restart")
        self.quit_to_menu_button = Button(0, 0, height=TILE_SIZE * 0.7, width=3 * TILE_SIZE, center=True, text="Quit")


    def rebuild_layout(self, sw, sh):
        self.last_screen_size = (sw, sh)

        self.dark_overlay = pygame.Surface(self.last_screen_size)
        self.dark_overlay.set_alpha(160)
        self.dark_overlay.fill((0, 0, 0))

        button = self.restart_button
        button2 = self.quit_to_menu_button

        button.transform.position = Vector2(sw // 2 - button.transform.width // 2, sh * 0.7 - button.transform.height // 2)
        button2.transform.position = Vector2(sw // 2 - button2.transform.width // 2, sh * 0.7 - button2.transform.height // 2 + TILE_SIZE)

        self.title.x, self.title.y = sw//2, sh//2


    def handle_event(self, event):
        if not self.active:
            return

        self.restart_button.handle_event(event)
        self.quit_to_menu_button.handle_event(event)


    def update(self, mouse_pos):
        if not self.active:
            return

        self.restart_button.update(mouse_pos)
        self.quit_to_menu_button.update(mouse_pos)


    def draw(self, screen, camera):
        if not self.active:
            return

        if screen.get_size() != self.last_screen_size:
            self.rebuild_layout(screen.get_width(), screen.get_height())

        screen.blit(self.dark_overlay, (0, 0))
        self.title.draw(screen, camera, center=True, shadow=True)
        self.restart_button.draw(screen, camera, shadow=True)
        self.quit_to_menu_button.draw(screen, camera, shadow=True)


class DeathScreen(GameStateScreen):
    def __init__(self, player):
        super().__init__(text="You have died!", color=COLORS[14])
        self.player = player

    def update(self, mouse_pos):
        if self.player.stats.death_timer - 30 <= 0:
            self.active = True

        super().update(mouse_pos)


class PauseScreen(GameStateScreen):
    def __init__(self, player, main_menu):
        super().__init__(text="Paused", color=COLORS[5])
        self.player = player
        self.main_menu = main_menu

    def handle_event(self, event):
        if event.type == pygame.WINDOWFOCUSLOST and not self.main_menu.active and not self.player.stats.is_dead:
            self.active = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE and not self.player.stats.is_dead:
                self.active = not self.active

        super().handle_event(event)
