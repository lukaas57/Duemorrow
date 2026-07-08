import pygame.transform

from utils import resource_path


class SpriteComponent:

    def __init__(self, transform, image_path="game/assets/placeholder.png"):
        self.transform = transform
        self.image = None
        self.set_image(image_path)

    def set_image(self, image_path):
        self.image = pygame.transform.scale(
            pygame.image.load(resource_path(image_path)).convert_alpha(),
            (int(self.transform.width), int(self.transform.height)))

    def draw(self, screen):
        screen.blit(self.image, (self.transform.x, self.transform.y))
