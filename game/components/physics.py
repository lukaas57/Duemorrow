import math

from utils import TILE_SIZE


class CombatPhysicsComponent:
    def __init__(self, entity):
        self.entity = entity

        self.knockback_x = 0
        self.knockback_y = 0
        self.friction = 0.85

    def apply_knockback(self, source_transform, force=5):
        me = self.entity.transform.get_center()
        source = source_transform.get_center()

        dx = me[0] - source[0]
        dy = me[1] - source[1]

        distance = math.sqrt(dx**2 + dy**2)

        if distance == 0:
            return

        self.knockback_x = (dx / distance) * force
        self.knockback_y = (dy / distance) * force

    def is_being_knocked_back(self):
        return math.sqrt(self.knockback_x**2 + self.knockback_y**2) > 1.5

    def update(self, dt):
        transform = self.entity.transform

        transform.x += self.knockback_x * TILE_SIZE * dt
        transform.y += self.knockback_y * TILE_SIZE * dt

        adjusted_friction = self.friction ** (60 * dt)

        self.knockback_x *= adjusted_friction
        self.knockback_y *= adjusted_friction

        if abs(self.knockback_x) < 0.1: self.knockback_x = 0
        if abs(self.knockback_y) < 0.1: self.knockback_y = 0