import random

import pygame.key

from game.components.transform import TransformComponent
from utils import TILE_SIZE


def follow_target(self_transform: TransformComponent, target_transform: TransformComponent, self_speed: int | float):
    dx = target_transform.x - self_transform.x
    dy = target_transform.y - self_transform.y

    direction_x = 1 if dx > 0 else (-1 if dx < 0 else 0)
    direction_y = 1 if dy > 0 else (-1 if dy < 0 else 0)

    if direction_x != 0 and direction_y != 0:
        self_speed = int(self_speed * 0.7)

    if abs(dx) < self_speed:
        self_transform.x = target_transform.x
    else:
        self_transform.x += direction_x * self_speed

    if abs(dy) < self_speed:
        self_transform.y = target_transform.y
    else:
        self_transform.y += direction_y * self_speed


class MovementComponent:
    def __init__(self, player):
        self.player = player

        self.input_stack = []

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.input_stack.append("left")
            elif event.key == pygame.K_RIGHT:
                self.input_stack.append("right")
            elif event.key == pygame.K_UP:
                self.input_stack.append("up")
            elif event.key == pygame.K_DOWN:
                self.input_stack.append("down")

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT and "left" in self.input_stack:
                self.input_stack.remove("left")
            elif event.key == pygame.K_RIGHT and "right" in self.input_stack:
                self.input_stack.remove("right")
            elif event.key == pygame.K_UP and "up" in self.input_stack:
                self.input_stack.remove("up")
            elif event.key == pygame.K_DOWN and "down" in self.input_stack:
                self.input_stack.remove("down")

    def update(self):
        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if keys[pygame.K_LEFT]:
            dx += -1
        if keys[pygame.K_RIGHT]:
            dx += 1
        if keys[pygame.K_UP]:
            dy += -1
        if keys[pygame.K_DOWN]:
            dy += 1

        if self.input_stack:
            self.player.transform.direction = self.input_stack[-1]

        if dx != 0 and dy != 0:
            dx *= 0.7
            dy *= 0.7

        transform = self.player.transform
        speed = self.player.stats.current_speed.value

        transform.x += dx * speed
        transform.y += dy * speed


class AiMovementComponent:
    def __init__(self, entity, target=None, following_distance=300):
        self.entity = entity

        self.timer = 0
        self.direction_x = 0
        self.direction_y = 0

        self.target = target
        self.following_distance = following_distance

    def update(self):
        if self.target:
            if self.entity.transform.get_distance(self.target.transform) <= self.following_distance and not self.target.stats.is_dead:
                follow_target(self.entity.transform, self.target.transform, self.entity.stats.current_speed.value)
                return
        self.random_movement()

    def random_movement(self):
        if self.timer <= 0:
            self.timer = random.randint(60, 180)
            directions = [-1, 0, 1]

            self.direction_x = random.choice(directions)
            self.direction_y = random.choice(directions)

        elif self.timer >= 0:
            current_speed = self.entity.stats.current_speed.value

            if self.direction_x != 0 and self.direction_y != 0:
                current_speed = int(current_speed * 0.7)

            self.entity.transform.x += self.direction_x * current_speed
            self.entity.transform.y += self.direction_y * current_speed

            self.timer -= 1
