import pygame
from pygame import Surface

from game.tools.camera import Camera
from utils import resource_path


class TextComponent:
    def __init__(self, x: int, y: int, text: str, font="game/assets/fonts/PressStart2P.ttf", size=24, color="white"):
        self.font = pygame.font.Font(resource_path(font), size)
        self.text = text
        self.x = x
        self.y = y
        self.color = color

    def set_text(self, text: str) -> None:
        self.text = text

    def draw(self, screen: Surface, camera: Camera, center=False) -> None:
        text_surface = self.font.render(self.text, False, self.color)

        draw_pos = camera.apply(self)

        if center:
            text_rect = text_surface.get_rect(center=draw_pos)
            screen.blit(text_surface, text_rect)
        else:
            screen.blit(text_surface, draw_pos)