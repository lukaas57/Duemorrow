import random

from game.entities.enemy import Enemy
from utils import load_json_list, TILE_SIZE, resource_path


class EntityManager:
    def __init__(self, player):
        self.player = player
        self.enemies = []
        self.resource_drops = []
        self.obstacles = []

        self.enemy_list = load_json_list(resource_path("game/entities/enemies.json"))

        self.enemies_killed = 0
        self.map_size = None

    def add_enemy(self, name, x=None, y=None):
        if not x and not y:
            x_tiles, y_tiles = 10, 10
            if self.map_size:
                x_tiles, y_tiles = self.map_size

            x = random.randint(TILE_SIZE, TILE_SIZE * x_tiles)
            y = random.randint(TILE_SIZE, TILE_SIZE * y_tiles)

        entity = self.enemy_list[name]
        sprite = entity["sprite"]
        stats = entity["stats"]
        combat = entity["combat"]
        drops = entity["drops"]

        enemy = Enemy(x,y, width=sprite["width"]*TILE_SIZE, height=sprite["height"]*TILE_SIZE,
                      sprite=sprite["sprite"], dead_sprite=sprite["dead_sprite"],
                      target=self.player,
                      hp=stats["hp"], speed=stats["speed"], damage=stats["damage"])

        enemy.movement.following_distance = combat["follow_distance"]
        enemy.combat.attack_cooldown = combat["attack_cooldown"]
        enemy.stats.coins.value = random.randint(drops["coins"][0], drops["coins"][1])
        enemy.stats.xp.value = drops["xp"]

        self.enemies.append(enemy)

    def add_resource_drop(self, resource):
        self.resource_drops.append(resource)

    def handle_event(self, event):
        self.player.handle_event(event, self.enemies)

    def set_obstacles(self, obstacles):
        self.obstacles = obstacles

    def update(self, dt, tilemap=None):
        # player
        self.player.update(dt,tilemap)

        # resource drops
        for resource in self.resource_drops[:]:
            resource.update(self.player, dt)

            if resource.expired:
                self.resource_drops.remove(resource)

        # enemies
        for enemy in self.enemies[:]:
            enemy.update(dt, self.enemies, tilemap)

            if enemy.stats.death_timer <= 0:
                self.resource_drops.extend(enemy.drop_resources())
                self.enemies.remove(enemy)
                self.enemies_killed += 1
                self.player.stats.add_kill()


    def draw(self, screen, camera):
        render_list = [self.player]
        render_list.extend(self.resource_drops)
        render_list.extend(self.enemies)
        render_list.extend(self.obstacles)

        render_list.sort(key=lambda  obj: (obj.transform.y + obj.transform.height))

        for obj in render_list:
            obj.draw(screen, camera)


    def draw_ui(self, screen, camera):
        # player bar
        self.player.draw_ui(screen, camera)

        # enemy bar
        for enemy in self.enemies:
            enemy.draw_ui(screen, camera)
