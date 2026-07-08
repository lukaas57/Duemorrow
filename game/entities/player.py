from game.components.movement import MovementComponent
from game.components.sprite import SpriteComponent
from game.components.stats import StatsComponent
from game.components.transform import TransformComponent
from utils import *

class Player:

    def __init__(self):
        self.transform = TransformComponent(WIDTH//2,HEIGHT//2)
        self.stats = StatsComponent(100, 10)
        self.movement = MovementComponent(self)
        self.sprite = SpriteComponent(self.transform)

    def draw(self, screen):
        self.sprite.draw(screen)

    def update(self):
        self.movement.update()

    def handle_event(self, event):
        self.movement.handle_event(event)