class EntityManager:
    def __init__(self, player):
        self.player = player
        self.enemies = []
        self.resource_drops = []
        self.obstacles = []

        self.enemies_killed = 0

    def add_enemy(self, enemy):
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
