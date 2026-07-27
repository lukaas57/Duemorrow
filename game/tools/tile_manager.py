import pygame
from utils import *

def load_map_layer(layer):
    map_layer = []

    with open(resource_path(layer), 'r') as f:
        rows = f.read().split('\n')
        for row in rows:
            map_layer.append(row.split(','))

    return map_layer

class TileMap:
    def __init__(self, tileset_img, map_layer1, map_layer2):
        self.tileset = pygame.image.load(resource_path(tileset_img)) .convert_alpha()
        set_width, set_height = self.tileset.get_size()

        self.tiles = []

        for y in range(0, set_height, TILE_RES):
            for x in range(0, set_width, TILE_RES):
                tile = self.tileset.subsurface(pygame.Rect(x,y,TILE_RES, TILE_RES))
                tile = pygame.transform.scale(tile, (TILE_SIZE, TILE_SIZE))
                self.tiles.append(tile)

        self.map_layer1 = load_map_layer(map_layer1)
        self.map_layer2 = load_map_layer(map_layer2)

        self.noncollide_tiles = ['11', '3', '4']
        self.obstacles = ['40', '31']

    def tile_collision(self, position):
        tile_x = int(position.x // TILE_SIZE)
        tile_y = int(position.y // TILE_SIZE)

        if self.map_layer1[tile_y][tile_x] in self.noncollide_tiles:
            return False
        return True

    def draw_layer(self, layer, screen, camera):
        for y, row in enumerate(layer):
            for x, tile in enumerate(row):
                if tile == -1:
                    continue

                draw_x = x * TILE_SIZE - camera.x
                draw_y = y * TILE_SIZE - camera.y

                if -TILE_SIZE < draw_x < WIDTH and -TILE_SIZE < draw_y < HEIGHT:
                    screen.blit(self.tiles[int(tile)], (draw_x, draw_y))


    def draw(self, screen, camera):
        self.draw_layer(self.map_layer1, screen,camera)
        self.draw_layer(self.map_layer2, screen,camera)
