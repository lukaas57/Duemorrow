import math

import pygame

from utils import TILE_SIZE


class TransformComponent:
    def __init__(self, x, y, width=TILE_SIZE, height=TILE_SIZE, direction="down"):
        self.x = x
        self.y = y

        self.width = width
        self.height = height

        self.direction = direction

    def get_center(self):
        return self.x + self.width / 2, self.y + self.height / 2

    def get_distance(self, other_transform):
        ax, ay = self.get_center()
        bx, by = other_transform.get_center()

        return math.sqrt((ax - bx) ** 2 + (ay - by) ** 2)

    def get_rect(self, scale=1.0):
        new_width = self.width * scale
        new_height = self.height * scale

        offset_x = (self.width - new_width) / 2
        offset_y = (self.height - new_height) / 2

        return pygame.Rect(
            int(self.x + offset_x),
            int(self.y + offset_y),
            int(new_width),
            int(new_height)
        )