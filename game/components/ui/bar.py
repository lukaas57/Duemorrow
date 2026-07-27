import pygame

from game.tools.camera import Camera
from utils import PIXEL_SIZE, COLORS


class BarComponent:
    def __init__(self, base, maximum, transform, offset_y=0, width=100, height=8, color=(195,56,70)):
        self.base = base
        self.maximum = maximum

        self.transform = transform

        self.width = width
        self.height = height

        self.color = color

        self.ratio = None

        self.offset_y = offset_y

    def draw(self, screen, camera: Camera):
        self.ratio = self.base.value / self.maximum.value

        cam_x, cam_y = camera.apply(self.transform)

        x = cam_x - self.width // 2 + self.transform.width // 2
        y = cam_y - self.height * 3 - self.offset_y

        pygame.draw.rect(screen, COLORS[0], (x-PIXEL_SIZE, y-PIXEL_SIZE, self.width+PIXEL_SIZE*2, self.height+PIXEL_SIZE*2))
        pygame.draw.rect(screen, COLORS[1], (x, y, self.width, self.height))
        pygame.draw.rect(screen, self.color, (x, y, int(self.ratio*self.width), self.height))