from game.components.sprite import SpriteComponent
from game.components.stats import StatsComponent
from game.components.transform import TransformComponent
from game.components.ui.bar import BarComponent
from utils import *


class Enemy:
    def __init__(self, x=200, y=200):
        self.transform = TransformComponent(x,y)
        self.stats = StatsComponent(100, 7, 10)
        self.hp_bar = BarComponent(self.stats.current_hp, self.stats.max_hp, self.transform)

        self.sprite = SpriteComponent(self.transform)

    def update(self):
        pass

    def draw(self, screen):
        self.sprite.draw(screen)
        self.hp_bar.draw(screen)