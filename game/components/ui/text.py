import pygame
from pygame import Surface

from game.tools.camera import Camera
from utils import resource_path, PIXEL_SIZE, COLORS


class TextComponent:
    def __init__(self, x: int, y: int, text: str, font="game/assets/fonts/PressStart2P.ttf", size=24, color=COLORS[4]):
        self.font = pygame.font.Font(resource_path(font), size)
        self.text = text
        self.x = x
        self.y = y
        self.color = color

    def set_text(self, text: str) -> None:
        self.text = text

    def draw(self, screen: Surface, camera: Camera, center=False, shadow=False) -> None:
        text_surface = self.font.render(self.text, False, self.color)
        shadow_surface = self.font.render(self.text, False, COLORS[0])

        draw_pos = camera.apply(self)

        if shadow:
            shadow_draw_pos = draw_pos[0], draw_pos[1] + PIXEL_SIZE
            if center:
                shadow_rect = shadow_surface.get_rect(center=shadow_draw_pos)
                screen.blit(shadow_surface, shadow_rect)
            else:
                screen.blit(shadow_surface, shadow_draw_pos)

        if center:
            text_rect = text_surface.get_rect(center=draw_pos)
            screen.blit(text_surface, text_rect)
        else:
            screen.blit(text_surface, draw_pos)