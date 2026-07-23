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
        self.stats = StatsComponent(100, 7, 10, energy=10, defense=0)
        self.hp_bar = BarComponent(self.stats.current_hp, self.stats.max_hp, self.transform, color='green')

        self.sprite = SpriteComponent(self.transform, image_path="game/assets/textures/entities/player.png")

        self.movement = MovementComponent(self)
        self.combat = CombatComponent(self)

        self.death_visual_set = False

    def draw(self, screen):
        self.sprite.draw(screen)
        self.combat.draw(screen)
        if not self.stats.is_dead:
            self.hp_bar.draw(screen)

    def update(self, dt):
        self.stats.update()

        if self.stats.is_dead:
            if not self.death_visual_set:
                self.sprite.set_image("game/assets/textures/entities/player_dead.png")
                self.death_visual_set = True
            return

        self.movement.update()
        self.combat.update(dt)

    def handle_event(self, event, entities):
        if self.stats.is_dead:
            return
        self.movement.handle_event(event)
        self.combat.handle_event(event, entities)