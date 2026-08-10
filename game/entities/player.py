from idlelib.colorizer import color_config

from game.components.combat import CombatComponent
from game.components.movement import MovementComponent
from game.components.sprite import SpriteComponent
from game.components.stats import StatsComponent
from game.components.transform import TransformComponent
from game.components.ui.bar import BarComponent
from utils import *
from  game.tools.camera import Camera

class Player:

    def __init__(self, x=WIDTH//2 - TILE_SIZE//2,y=HEIGHT//2 - TILE_SIZE//2):
        self.transform = TransformComponent(x,y)
        self.stats = StatsComponent(100, 4, 10, xp=0,energy=2, defense=0)

        self.sprite = SpriteComponent(self.transform, image_path="game/assets/textures/entities/player.png")

        self.movement = MovementComponent(self)
        self.combat = CombatComponent(self)

        self.hp_bar = BarComponent(self.stats.current_hp, self.stats.max_hp, self.transform, color=COLORS[8])
        self.energy_bar = BarComponent(self.stats.current_energy, self.stats.max_energy, self.transform, height=4, color=COLORS[10], offset_y=1, indicator_val=self.combat.energy_cost)

        self.death_visual_set = False

    def draw(self, screen, camera: Camera):
        self.sprite.draw(screen, camera)
        self.combat.draw(screen, camera)

    def draw_ui(self, screen, camera: Camera):
        if not self.stats.is_dead:
            self.hp_bar.draw(screen, camera)
            self.energy_bar.draw(screen, camera)

    def update(self, dt, tilemap=None):
        self.stats.update(dt)

        if self.stats.is_dead:
            if not self.death_visual_set:
                self.sprite.set_image("game/assets/textures/entities/player_dead.png")
                self.death_visual_set = True
            return

        self.movement.update(dt, tilemap)
        self.combat.update(dt, tilemap)

    def handle_event(self, event, entities):
        if self.stats.is_dead:
            return
        self.movement.handle_event(event)
        self.combat.handle_event(event, entities)