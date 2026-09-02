import pygame.mouse

from game.components.sprite import SpriteComponent
from game.components.transform import TransformComponent
from utils import TILE_SIZE


class Cursor:
    def __init__(self):
        pygame.mouse.set_visible(False)
        self.active = True
        self.transform = TransformComponent(0,0, TILE_SIZE//2, TILE_SIZE//2)
        self.sprite = SpriteComponent(self.transform,"game/assets/textures/cursor.png")

    def update(self):
        if not self.active:
            return

        mouse_pos = pygame.mouse.get_pos()
        self.transform.x, self.transform.y = mouse_pos[0], mouse_pos[1]

    def draw(self, screen, camera):
        self.sprite.draw(screen, camera)