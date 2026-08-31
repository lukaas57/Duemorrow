import random

import pygame
from pygame import Vector2

from game.entities.obstacle import Obstacle
from utils import *

def load_map_layer(layer):
    map_layer = []

    with open(layer, 'r') as f:
        rows = f.read().split('\n')
        for row in rows:
            map_layer.append(row.split(','))

    return map_layer

class TileMap:
    def __init__(self, tileset_img, map_layer1, map_layer2):
        self.tileset = pygame.image.load(tileset_img) .convert_alpha()
        set_width, set_height = self.tileset.get_size()

        self.tiles = []

        for y in range(0, set_height, TILE_RES):
            for x in range(0, set_width, TILE_RES):
                tile = self.tileset.subsurface(pygame.Rect(x,y,TILE_RES, TILE_RES))
                tile = pygame.transform.scale(tile, (TILE_SIZE, TILE_SIZE))
                self.tiles.append(tile)

        self.map_layer1 = load_map_layer(map_layer1)
        self.map_layer2 = load_map_layer(map_layer2)

        self.free_tiles = None

        self.noncollide_tiles = ['11', '3', '4']
        self.obstacle = ['40', '31']
        self.obstacle_parts = ['30',]

        self.load_free_tiles()

    def load_free_tiles(self):
        self.free_tiles = []

        for y, row in enumerate(self.map_layer1):
            for x, tile in enumerate(row):
                if tile in self.noncollide_tiles:
                    self.free_tiles.append((y, x))


    def get_free_tile(self, vector=None, distance=1):
        if not self.free_tiles:
            print("No free tiles initialized!")
            return None

        if not vector:
            return random.choice(self.free_tiles)
        else:
            x, y = vector.x //TILE_SIZE, vector.y//TILE_SIZE
            new_free_tiles = [tile for tile in self.free_tiles if max(abs(x - tile[1]), abs(y - tile[0])) > distance]
            return random.choice(new_free_tiles)


    def obstacle_collision(self, entity_pos: Vector2, move_vector: Vector2):
        player_center = entity_pos + Vector2(TILE_SIZE // 2, TILE_SIZE // 2)

        tile_x = int(player_center.x // TILE_SIZE)
        tile_y = int(player_center.y // TILE_SIZE)

        radius = TILE_SIZE//2

        if self.map_layer2[tile_y][tile_x] in self.obstacle:
            obstacle_center = Vector2(tile_x * TILE_SIZE + radius, tile_y * TILE_SIZE + radius)
            distance = player_center.distance_to(obstacle_center)

            if radius + radius > distance > 0:
                out_vector = (player_center - obstacle_center).normalize()

                into_obstacle = move_vector.dot(out_vector)
                if into_obstacle >= 0:
                    return None

                tangent = Vector2(-out_vector.y,out_vector.x)

                if move_vector.dot(tangent) < 0:
                    tangent *= -1

                return tangent * move_vector.dot(tangent)
        return None

    def get_obstacles(self):
        obstacles = []
        for y, row in enumerate(self.map_layer2):
            for x, tile in enumerate(row):
                if tile == -1:
                    continue

                obs_x = x * TILE_SIZE
                obs_y = y * TILE_SIZE

                if tile in self.obstacle_parts:
                    obstacles.append(Obstacle(obs_x,obs_y,self.tiles[int(tile)], height=TILE_SIZE + TILE_SIZE * 0.75))
                else:
                    obstacles.append(Obstacle(obs_x,obs_y,self.tiles[int(tile)]))
        return obstacles


    def tile_collision(self, position):
        tile_x = int((position.x + TILE_SIZE//2) // TILE_SIZE)
        tile_y = int((position.y + TILE_SIZE * 0.8) // TILE_SIZE)

        if self.map_layer1[tile_y][tile_x] in self.noncollide_tiles:
            return False
        return True

    def draw_layer(self, layer, screen, camera):
        sw, sh = screen.get_width(), screen.get_height()

        for y, row in enumerate(layer):
            for x, tile in enumerate(row):
                if tile == -1:
                    continue

                draw_x = x * TILE_SIZE - camera.x
                draw_y = y * TILE_SIZE - camera.y

                if -TILE_SIZE < draw_x < sw and -TILE_SIZE < draw_y < sh:
                    screen.blit(self.tiles[int(tile)], (draw_x, draw_y))
