from utils import *
import math
import pygame

class Entity:

    def  __init__(self, image="game/assets/placeholder.png", size=TILE_SIZE, x=WIDTH//2, y=HEIGHT//2, speed=0):
        self.x = x
        self.y = y
        self.speed = speed
        self.image = pygame.transform.scale(pygame.image.load(resource_path(image)).convert_alpha(), (size, size))

    def get_rect(self):
        return self.image.get_rect(center=(self.x, self.y))

    def draw(self, screen):
        screen.blit(self.image, self.get_rect())

    def get_distance(self, other):
        return math.hypot(self.x - other.x, self.y - other.y)