import pygame.transform
from pygame import Vector2

from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from utils import TILE_SIZE, PIXEL_SIZE


class MainMenu:

    def __init__(self):
        self.title = TextComponent(0,0, "Duemorrow", size=50)
        self.version = TextComponent(0,0, "Alpha 0.1.2")

        self.buttons = [
            Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Play"),
            # Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Settings"),
            # Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Credits"),
            Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Quit")
        ]

        self.last_screen_size = (0, 0)
        self.active = True

        self.background = pygame.transform.scale(pygame.image.load("game/assets/maps/forest.png").convert_alpha(), (480 * 4, 480 * 4))
        self.background_position = Vector2(0,0)
        self.increment = Vector2(80, 40)

        self.overlay = pygame.Surface((480 * 4, 480 * 4), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 75))

    def rebuild_layout(self, sw, sh):
        self.title.x, self.title.y = sw//2, sh*0.1
        self.version.x, self.version.y = 10, sh-34

        offset = PIXEL_SIZE * 3
        height = len(self.buttons) * self.buttons[0].transform.height + (len(self.buttons)-1) * offset
        screen_center_y = sh//2
        draw_y = screen_center_y - height//2 + self.buttons[0].transform.height//2

        for i, button in enumerate(self.buttons):
            button.update_position(sw//2, draw_y + (i * (offset + button.transform.height)))

    def handle_event(self, event):
        if not self.active:
            return

        for button in self.buttons:
            button.handle_event(event)

    def update(self, mouse_pos, dt):
        if not self.active:
            return

        if self.background_position.x >= 200 or self.background_position.x <= -self.background.get_width() + 500:
            self.increment.x = -self.increment.x

        if self.background_position.y >= 200 or self.background_position.y <= -self.background.get_height() + 500:
            self.increment.y = -self.increment.y

        self.background_position += self.increment * dt

        for button in self.buttons:
            button.update(mouse_pos)

    def draw(self, camera, screen):
        if not self.active:
            return

        screen.blit(self.background, self.background_position)
        screen.blit(self.overlay, (0,0))

        if screen.get_size() != self.last_screen_size:
            self.rebuild_layout(screen.get_width(), screen.get_height())

        self.title.draw(screen, camera, center=True, shadow=True)
        self.version.draw(screen, camera, shadow=True)

        for button in self.buttons:
            button.draw(screen, camera, shadow=True)
