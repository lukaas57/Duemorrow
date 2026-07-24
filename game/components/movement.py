import random

import pygame.key
from pygame.math import Vector2
from utils import FPS


def move_towards(self_vector: Vector2, target_vector: Vector2, self_speed: int | float):
    distance = self_vector.distance_to(target_vector)

    if distance <= self_speed:
        self_vector.update(target_vector)
        return

    direction = target_vector - self_vector
    self_vector += (direction / distance) * self_speed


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
        self.destination = Vector2(0,0)

        self.target = target
        self.following_distance = following_distance

    def update(self):
        if self.target:
            if self.entity.transform.get_distance(self.target.transform) <= self.following_distance and not self.target.stats.is_dead:
                move_towards(self.entity.transform.position, self.target.transform.position, self.entity.stats.current_speed.value)
                return
        self.random_movement()

    def random_movement(self):
        if self.timer <= 0:
            self.timer = random.randint(FPS, FPS*3)

            offset = Vector2(random.randint(-500, 500),random.randint(-500, 500))
            self.destination = self.entity.transform.position + offset

        move_towards(self.entity.transform.position, self.destination, self.entity.stats.current_speed.value)
        self.timer -= 1