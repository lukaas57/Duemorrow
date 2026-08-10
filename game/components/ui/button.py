import pygame
from pygame import Vector2

from game.components.transform import TransformComponent
from game.components.ui.text import TextComponent
from utils import TILE_SIZE, COLORS, PIXEL_SIZE


def placeholder():
    print("Button has no function yet")

class Button:
    def __init__(self, x, y, width=TILE_SIZE, height=TILE_SIZE, color=COLORS[1], on_click=placeholder, center=False, text=None):
        self.transform = TransformComponent(x, y, width, height)

        self.center = center

        self.text = None

        if text:
            self.text = TextComponent(width//2, height//2, text=text)

        if center:
            self.transform.position -= Vector2(width//2, height//2)

        self.color = color

        self.surface = pygame.Surface((width, height))
        self.shadow_surface = self.surface.copy()
        self.shadow_surface.fill(COLORS[0])

        self.set_color(self.color)

        self.on_click = None
        self.set_on_click(on_click)

        self.hovering = False

    def update_position(self, x, y):
        transform = self.transform
        transform.position = Vector2(x, y)

        if self.center:
            self.transform.position -= Vector2(transform.width//2, transform.height//2)

    def set_color(self, new_color):
        self.color = new_color
        self.surface.fill(self.color)

    def set_on_click(self, on_click):
        self.on_click = on_click

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.hovering:
                    self.on_click()

    def update(self, mouse_pos: Vector2):
        is_mouse_over = (
                self.transform.x <= mouse_pos.x <= self.transform.x + self.transform.width and
                self.transform.y <= mouse_pos.y <= self.transform.y + self.transform.height
        )

        if is_mouse_over and not self.hovering:
            self.hovering = True
            self.set_color(COLORS[2])
            self.shadow_surface.fill(COLORS[1])
            if self.text: self.text.set_color(COLORS[10])
        elif not is_mouse_over and self.hovering:
            self.hovering = False
            self.set_color(COLORS[1])
            self.shadow_surface.fill(COLORS[0])
            if self.text: self.text.set_color(COLORS[4])

    def draw(self, screen, camera, shadow=False):
        if shadow:
            screen.blit(self.shadow_surface, self.transform.position + Vector2(0,PIXEL_SIZE))

        screen.blit(self.surface, self.transform.position)
        if self.text:
            self.text.draw(self.surface,camera, center=True, shadow=True)

