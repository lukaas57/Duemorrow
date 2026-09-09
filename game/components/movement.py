import random

import pygame.key
from pygame.math import Vector2
from utils import TILE_SIZE

def calculate_separation(self_vector: Vector2, entities, radius: float = 40.0) -> Vector2:
    separation = Vector2(0, 0)

    for entity in entities:
        if entity.transform.position is self_vector:
            continue

        dist = self_vector.distance_to(entity.transform.position)

        if 0 < dist < radius:
            push_dir = self_vector - entity.transform.position
            separation += push_dir / dist

    return separation

def move_towards_with_separation(self_vector: Vector2, target_vector: Vector2, self_speed: int | float, entities, dt, radius=40.0, separation_weight=30.0, stop_distance=TILE_SIZE//2, tilemap=None):
    dist_to_target = self_vector.distance_to(target_vector)

    if dist_to_target <= stop_distance:
        return

    separation = calculate_separation(self_vector, entities, radius)
    updated_target = target_vector + (separation * separation_weight)

    if tilemap and self_vector != updated_target:
        direction = (updated_target - self_vector).normalize()
        frame_speed = self_speed * TILE_SIZE * dt
        new_pos = self_vector + direction * frame_speed

        slide_vector = tilemap.obstacle_collision(new_pos, direction)
        if slide_vector:
            updated_target = self_vector + slide_vector * frame_speed

    move_towards(self_vector, updated_target, self_speed, dt)


def move_towards(self_vector: Vector2, target_vector: Vector2, self_speed: int | float, dt):
    distance = self_vector.distance_to(target_vector)

    if distance == 0:
        return

    step_distance = self_speed * TILE_SIZE * dt
    step = min(step_distance, distance)

    direction = (target_vector - self_vector) / distance
    self_vector += direction * step


class MovementComponent:
    def __init__(self, player):
        self.player = player
        self.velocity = Vector2(0,0)
        self.input_stack = []

    @property
    def is_moving(self) -> bool:
        return self.velocity != (0, 0)


    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                self.input_stack.append("left")
            elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                self.input_stack.append("right")
            elif event.key == pygame.K_UP or event.key == pygame.K_w:
                self.input_stack.append("up")
            elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                self.input_stack.append("down")

        elif event.type == pygame.KEYUP:
            if (event.key == pygame.K_LEFT or event.key == pygame.K_a) and "left" in self.input_stack:
                self.input_stack.remove("left")
            elif (event.key == pygame.K_RIGHT or event.key == pygame.K_d) and "right" in self.input_stack:
                self.input_stack.remove("right")
            elif (event.key == pygame.K_UP or event.key == pygame.K_w) and "up" in self.input_stack:
                self.input_stack.remove("up")
            elif (event.key == pygame.K_DOWN or event.key == pygame.K_s) and "down" in self.input_stack:
                self.input_stack.remove("down")

    def update(self, dt, tilemap=None):
        keys = pygame.key.get_pressed()

        move_vector = Vector2(0,0)
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:  move_vector.x -= 1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]: move_vector.x += 1
        if keys[pygame.K_UP] or keys[pygame.K_w]:    move_vector.y -= 1
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:  move_vector.y += 1

        if self.input_stack:
            self.player.transform.direction = self.input_stack[-1]

        if move_vector.length_squared() == 0:
            self.velocity = Vector2(0, 0)
            return
        move_vector = move_vector.normalize()

        player_vector = self.player.transform.position
        speed_in_pixels = self.player.stats.current_speed.value * TILE_SIZE
        self.velocity = move_vector * speed_in_pixels
        speed = speed_in_pixels * dt

        new_pos = player_vector + move_vector * speed
        if tilemap:
            if tilemap.tile_collision(new_pos):
                pos_x = player_vector + Vector2(move_vector.x * speed, 0)
                if move_vector.x != 0 and not tilemap.tile_collision(pos_x):
                    player_vector.update(pos_x)
                    self.velocity = Vector2(move_vector.x, 0).normalize() * speed_in_pixels
                    return

                pos_y = player_vector + Vector2(0, move_vector.y * speed)
                if move_vector.y != 0 and not tilemap.tile_collision(pos_y):
                    player_vector.update(pos_y)
                    self.velocity = Vector2(0, move_vector.y).normalize() * speed_in_pixels
                    return

                self.velocity = Vector2(0, 0)
                return

            slide_vector = tilemap.obstacle_collision(new_pos, move_vector)
            if slide_vector:
                player_vector += slide_vector * speed
                self.velocity = slide_vector * speed_in_pixels
                return

        player_vector.update(new_pos)


class AiMovementComponent:
    def __init__(self, entity, target=None, following_distance=500):
        self.entity = entity

        self.timer = 0
        self.destination = Vector2(0,0)

        self.last_position = Vector2(entity.transform.position)
        self.is_moving = False

        self.target = target
        self.following_distance = following_distance

    def update(self, dt, entities, tilemap=None):
        if self.target and not self.target.stats.is_dead and self.entity.transform.get_distance(self.target.transform) <= self.following_distance :
                move_towards_with_separation(self.entity.transform.position, self.target.transform.position, self.entity.stats.current_speed.value, entities,  dt, tilemap=tilemap)
        else:
            self.random_movement(dt, entities, tilemap=tilemap)

        current_pos = self.entity.transform.position
        self.is_moving = current_pos.distance_to(self.last_position) > 0.001
        self.last_position = Vector2(current_pos)

    def random_movement(self, dt, entities, tilemap=None):
        if self.timer <= 0:
            self.timer = random.uniform(1.0, 3.0)

            offset = Vector2(random.randint(TILE_SIZE, TILE_SIZE * 29),random.randint(TILE_SIZE, TILE_SIZE * 29))
            # self.destination = self.entity.transform.position + offset
            self.destination = offset

        move_towards_with_separation(self.entity.transform.position, self.destination, self.entity.stats.current_speed.value, entities, dt, tilemap=tilemap)
        self.timer -= dt