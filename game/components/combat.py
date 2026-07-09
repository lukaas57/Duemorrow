import pygame

from game.components.sound import SoundComponent
from game.components.sprite import DirectionalSpriteComponent
from game.components.transform import TransformComponent


class CombatComponent:
    def __init__(self, entity):
        self.entity = entity
        self.is_attacking = False
        self.attack_duration = 0.15
        self.attack_timer = 0
        self.slash_transform = None
        self.slash_sprite = None
        self.attack_direction = self.entity.transform.direction

        self.slash_sound = SoundComponent("game/assets/sounds/slash.mp3")

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if not self.is_attacking:
                self.start_attack()

    def start_attack(self):
        self.is_attacking = True
        self.attack_timer = 0

        self.slash_sound.play()

        p_transform = self.entity.transform
        self.attack_direction = p_transform.direction

        if self.attack_direction in ("up", "down"):
            s_width = p_transform.height * 3
            s_height = p_transform.width
        else:
            s_width = p_transform.width
            s_height = p_transform.height * 3

        image_path = "game/assets/textures/slash1.png"

        self.slash_transform = TransformComponent(
            p_transform.x, p_transform.y, s_width, s_height
        )

        self.slash_transform.direction = self.attack_direction

        self.slash_sprite = DirectionalSpriteComponent(self.slash_transform, image_path)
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
        if self.is_attacking:
            self.attack_timer += dt
            self.update_slash_position()

            if self.attack_timer >= self.attack_duration:
                self.is_attacking = False
                self.slash_transform = None
                self.slash_sprite = None

    def draw(self, screen):
        if self.is_attacking and self.slash_sprite:
            self.slash_sprite.draw(screen)