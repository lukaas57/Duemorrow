import pygame
from utils import *

class Particle:

    def __init__(self, x, y, frames=None, animation_speed=0.3, flip_x=False, offset_x=0, offset_y=0, angle=0):
        self.x = x
        self.y = y
        self.offset_x = offset_x
        self.offset_y = offset_y
        self.angle = angle

        if frames is None:
            frames = [pygame.transform.scale(pygame.image.load(resource_path("game/assets/placeholder.png")).convert_alpha(),(TILE_SIZE, TILE_SIZE))]

        self.frames = frames
        self.current_frame = 0
        self.animation_speed = animation_speed
        self.flip_x = flip_x
        self.is_finished = False

    def get_rect(self):
        image = self.frames[int(self.current_frame)]
        if self.flip_x:
            image = pygame.transform.flip(image, True, False)
        return image.get_rect(center=(self.x, self.y))

    def update(self, object=None):

        if object is not None:
            self.follow_object(object)

        self.current_frame += self.animation_speed
        if self.current_frame >= len(self.frames):
            self.is_finished = True

    def follow_object(self, obj):
        self.x = obj.x + self.offset_x
        self.y = obj.y + self.offset_y

    def draw(self, screen):
        if self.is_finished:
            return

        image = self.frames[int(self.current_frame)]

        if self.flip_x:
            image = pygame.transform.flip(image, True, False)

        if self.angle != 0:
            image = pygame.transform.rotate(image, self.angle)

        rect = image.get_rect(center=(self.x, self.y))

        screen.blit(image, rect)

