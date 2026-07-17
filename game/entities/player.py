from idlelib.colorizer import color_config

from game.components.combat import CombatComponent
from game.components.movement import MovementComponent
from game.components.sprite import SpriteComponent
from game.components.stats import StatsComponent
from game.components.transform import TransformComponent
from game.components.ui.bar import BarComponent
from game.components.ui.tracker import ValueTrackerComponent
from utils import *

class Player:

    def __init__(self):
        self.transform = TransformComponent(WIDTH//2 - TILE_SIZE//2,HEIGHT//2 - TILE_SIZE//2)
        self.stats = StatsComponent(100, 7, 10)
        self.hp_bar = BarComponent(self.stats.current_hp, self.stats.max_hp, self.transform, color='green')
        self.dmg_tracker = ValueTrackerComponent(20,20, self.stats.damage, image_path="game/assets/textures/icons/damage.png")

        self.sprite = SpriteComponent(self.transform, image_path="game/assets/textures/entities/player.png")

        self.movement = MovementComponent(self)
        self.combat = CombatComponent(self)

    def draw(self, screen):
        self.sprite.draw(screen)
        self.hp_bar.draw(screen)
        self.combat.draw(screen)
        self.dmg_tracker.draw(screen)

    def update(self, dt):
        self.movement.update()
        self.combat.update(dt)
        self.dmg_tracker.update()

    def handle_event(self, event, entities):
        self.movement.handle_event(event)
        self.combat.handle_event(event, entities)