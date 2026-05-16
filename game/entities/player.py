import pygame.key
from utils import *
from game.entities import entity

class Player(entity.Entity):

    def __init__(self, image="game/assets/placeholder.png", size=TILE_SIZE, x=WIDTH//2, y=HEIGHT//2, speed=10):
        super().__init__(image, size, x, y, speed)

        self.inventory = []


    def get_items(self):
        inv = []
        self.inventory = inv


    def update(self):
        keys = pygame.key.get_pressed()
        speed = self.speed

        if (keys[pygame.K_DOWN] and (keys[pygame.K_RIGHT] or keys[pygame.K_LEFT])) or (
                keys[pygame.K_UP] and (keys[pygame.K_RIGHT] or keys[pygame.K_LEFT])):
            speed = self.speed * 0.7


        if keys[pygame.K_UP]:
            self.y -= speed

        if keys[pygame.K_DOWN]:
            self.y += speed

        if keys[pygame.K_RIGHT]:
            self.x += speed

        if keys[pygame.K_LEFT]:
            self.x -= speed

