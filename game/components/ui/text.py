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

    def set_color(self, color):
        self.color = color

    def draw(self, screen: Surface, camera: Camera, center=False, shadow=False) -> None:
        base_pos = camera.apply(self)
        line_height = self.font.get_linesize() + 4

        lines = self.text.split('\n')

        for i, line in enumerate(lines):
            text_surface = self.font.render(line, False, self.color)
            shadow_surface = self.font.render(line, False, COLORS[0])

            line_y = base_pos[1] + (i * line_height)

            if shadow:
                shadow_pos = (base_pos[0], line_y + PIXEL_SIZE)
                if center:
                    shadow_rect = shadow_surface.get_rect(center=shadow_pos)
                    screen.blit(shadow_surface, shadow_rect)
                else:
                    screen.blit(shadow_surface, shadow_pos)

            if center:
                text_rect = text_surface.get_rect(center=(base_pos[0], line_y))
                screen.blit(text_surface, text_rect)
            else:
                screen.blit(text_surface, (base_pos[0], line_y))