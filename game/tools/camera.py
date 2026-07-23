from game.components.transform import TransformComponent
from game.entities.player import Player
from utils import WIDTH, HEIGHT

class Camera:
    def __init__(self, target: TransformComponent):
        self.target = target
        self.x = target.get_center()[0] - WIDTH // 2
        self.y = target.get_center()[1] - HEIGHT // 2

    def apply(self, transform: TransformComponent):
        return transform.x - self.x, transform.y - self.y

    def update(self):
        self.x = self.target.get_center()[0] - WIDTH // 2
        self.y = self.target.get_center()[1] - HEIGHT // 2