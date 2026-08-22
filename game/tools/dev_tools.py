import pygame

from game.entities.enemy import Enemy
from game.entities.player import Player
from game.tools.camera import Camera


class DevTools:
    def __init__(self, entity_manager, player: Player, camera: Camera, enabled=True):
        self.enabled = enabled
        self.camera = camera
        self.entity_manager = entity_manager
        self.player = player


    def handle_event(self, event: pygame.event.Event):
        if not self.enabled:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F1:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                mouse_x, mouse_y = mouse_x + self.camera.x, mouse_y + self.camera.y
                self.entity_manager.add_enemy("zombie", mouse_x, mouse_y)

            if event.key == pygame.K_F2:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                mouse_x, mouse_y = mouse_x + self.camera.x, mouse_y + self.camera.y
                self.entity_manager.add_enemy("giant zombie", mouse_x, mouse_y)

            if event.key == pygame.K_F3:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                mouse_x, mouse_y = mouse_x + self.camera.x, mouse_y + self.camera.y
                self.entity_manager.add_enemy("flesh", mouse_x, mouse_y)