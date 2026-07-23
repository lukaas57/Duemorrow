import pygame

from game.entities.enemy import Enemy
from game.entities.player import Player


class DevTools:
    def __init__(self, enemies: list[Enemy], player: Player, enabled=True):
        self.enabled = enabled
        self.enemies = enemies
        self.player = player

    def handle_event(self, event: pygame.event.Event):
        if not self.enabled:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F1:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                self.enemies.append(Enemy(mouse_x, mouse_y, self.player))