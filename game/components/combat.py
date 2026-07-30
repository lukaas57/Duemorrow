import pygame
from game.components.sprite import DirectionalSpriteComponent, AnimationComponent
from game.components.transform import TransformComponent
from game.components.sound import SoundComponent
from utils import *

class CombatComponent:
    def __init__(self, entity):
        self.entity = entity
        self.is_attacking = False

        self.slash_transform = None
        self.slash_sprite = None
        self.slash_animation = None
        self.attack_direction = self.entity.transform.direction

        self.energy_cost = 1

        self.slash_sound = SoundComponent("game/assets/sounds/slash.mp3")

        self.slash_frames = [f"game/assets/textures/slash/slash{i}.png" for i in range(1, 5)]

    def handle_event(self, event, entities):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if not self.is_attacking and self.entity.stats.use_energy(self.energy_cost):
                self.start_attack()

                if self.slash_transform:
                    for entity in entities:
                        if entity == self.entity:
                            continue

                        if self.slash_transform.check_collision(entity.transform):
                            entity.stats.take_damage(self.entity)
                            entity.combat_physics.apply_knockback(self.entity.transform, self.entity.stats.knockback.value)

    def start_attack(self):
        self.is_attacking = True
        self.slash_sound.play()

        p_transform = self.entity.transform
        self.attack_direction = p_transform.direction

        if self.attack_direction in ("up", "down"):
            s_width = p_transform.height * 3
            s_height = p_transform.width
        else:
            s_width = p_transform.width
            s_height = p_transform.height * 3

        self.slash_animation = AnimationComponent(self.slash_frames, frame_duration=0.04, loop=False)

        self.slash_transform = TransformComponent(
            p_transform.x, p_transform.y, height=s_height, width=s_width
        )
        self.slash_transform.direction = self.attack_direction

        self.slash_sprite = DirectionalSpriteComponent(self.slash_transform, self.slash_animation.get_current_path())
        self.update_slash_position()

    def update_slash_position(self):
        if not self.slash_transform:
            return

        p_transform = self.entity.transform
        player_center_x = p_transform.x + p_transform.width / 2
        player_center_y = p_transform.y + p_transform.height / 2

        if self.attack_direction == "right":
            self.slash_transform.x = p_transform.x + p_transform.width
            self.slash_transform.y = player_center_y - self.slash_transform.height / 2
        elif self.attack_direction == "left":
            self.slash_transform.x = p_transform.x - self.slash_transform.width
            self.slash_transform.y = player_center_y - self.slash_transform.height / 2
        elif self.attack_direction == "up":
            self.slash_transform.x = player_center_x - self.slash_transform.width / 2
            self.slash_transform.y = p_transform.y - self.slash_transform.height
        elif self.attack_direction == "down":
            self.slash_transform.x = player_center_x - self.slash_transform.width / 2
            self.slash_transform.y = p_transform.y + p_transform.height

    def update(self, dt):
        if self.is_attacking and self.slash_animation:
            self.slash_animation.update(dt)

            self.slash_sprite.update_textures(self.slash_animation.get_current_path())

            self.update_slash_position()

            if self.slash_animation.is_finished:
                self.is_attacking = False
                self.slash_transform = None
                self.slash_sprite = None
                self.slash_animation = None

    def draw(self, screen, camera=None):
        if self.is_attacking and self.slash_sprite:
            self.slash_sprite.draw(screen, camera)

class AiBasicCombatComponent:
    def __init__(self, entity):
        self.entity = entity

        self.attack_cooldown = 1.0
        self.timer = 0.30

    def update(self, player, dt):
        if self.entity.transform.check_collision(player.transform):
            if self.timer > 0:
                self.timer -= dt

            if self.timer <= 0:
                player.stats.take_damage(self.entity)
                self.timer = 1.0
        else:
            self.timer = 0.30
