import random

from pygame import Vector2

from game.collectibles.resource import ResourceDrop
from game.components.combat import AiBasicCombatComponent
from game.components.movement import AiMovementComponent
from game.components.physics import CombatPhysicsComponent
from game.components.sprite import SpriteComponent, AnimationComponent, EntitySpriteComponent
from game.components.stats import StatsComponent
from game.components.transform import TransformComponent
from game.components.ui.bar import BarComponent
from game.tools.camera import Camera
from utils import *


class Enemy:
    def __init__(self, x=200, y=200, width=TILE_SIZE, height=TILE_SIZE, target=None, hp=100, speed=3, damage=10, sprite="game/assets/textures/entities/zombie.png"):
        self.transform = TransformComponent(x,y, width, height)
        self.stats = StatsComponent(hp, speed, damage)
        self.hp_bar = BarComponent(self.stats.current_hp, self.stats.max_hp, self.transform)

        self.target = target

        self.movement = AiMovementComponent(self, self.target)
        self.combat_physics = CombatPhysicsComponent(self) #TODO: maybe make it part of CombatComponent and refactor it so it's more universal

        self.combat = AiBasicCombatComponent(self)

        # TODO: make it so it changes according to the enemy
        # movement_frames = [f"game/assets/textures/entities/player_run_{i}.png" for i in range(1, 3)]
        # self.movement_sprite = AnimationComponent(movement_frames, 0.25, True)
        # self.sprite = SpriteComponent(self.transform, sprite)
        self.sprite = EntitySpriteComponent(self.transform, self.movement, self.stats, sprite)

        #
        # self.dead_sprite = dead_sprite
        # self.death_visual_set = False


    def drop_resources(self) -> list[ResourceDrop]:
        resources = [
            ResourceDrop(self.transform, self.stats.coins.value, "coin"),
            ResourceDrop(self.transform, self.stats.xp.value, "xp"),
        ]
        return resources

    def update(self, dt, entities, tilemap=None):
        self.stats.update(dt)

        self.sprite.update(dt)

        self.combat_physics.update(dt)

        if self.stats.is_dead:
            return

        # if self.stats.is_dead:
        #     if not self.death_visual_set:
        #         self.sprite.set_image(self.dead_sprite)
        #         self.death_visual_set = True
        #
        #     self.combat_physics.update(dt)
        #     return
        #
        # if self.movement.destination != Vector2(0,0):
        #     self.movement_sprite.update(dt)

        # self.combat_physics.update(dt)

        if self.combat_physics.is_being_knocked_back():
            return

        self.movement.update(dt, entities, tilemap)

        if self.target:
            self.combat.update(self.target, dt)

    def draw(self, screen, camera: Camera):
        # if self.movement.destination != Vector2(0,0):
        #     self.sprite.set_image(self.movement_sprite.get_current_path())
        # else:
        #     self.sprite.set_image("game/assets/textures/entities/player.png")
        self.sprite.draw(screen, camera)

    def draw_ui(self, screen, camera: Camera):
        if not self.stats.is_dead:
            self.hp_bar.draw(screen, camera)