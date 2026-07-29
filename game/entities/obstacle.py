from game.components.transform import TransformComponent
from utils import TILE_SIZE


class Obstacle:
    def __init__(self, x,y, sprite, height=TILE_SIZE * 0.75):
        self.sprite = sprite
        self.transform = TransformComponent(x,y,height=height)

    def draw(self, screen, camera):
        screen.blit(self.sprite, (self.transform.x - camera.x, self.transform.y - camera.y))