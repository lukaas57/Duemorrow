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
            (int(self.transform.width), int(self.transform.height))
        )

    def draw(self, screen):
        screen.blit(self.image, (self.transform.x, self.transform.y))


class DirectionalSpriteComponent(SpriteComponent):
    def __init__(self, transform, image_path="game/assets/placeholder.png"):
        self.transform = transform
        self.image = None

        raw_image = pygame.image.load(resource_path(image_path)).convert_alpha()

        raw_sprites = {
            "right": raw_image,
            "left": pygame.transform.flip(raw_image, True, False),
            "up": pygame.transform.rotate(raw_image, 90),
            "down": pygame.transform.rotate(raw_image, -90)
        }

        self.sprites = {}
        for direction, img in raw_sprites.items():
            self.sprites[direction] = pygame.transform.scale(
                img,
                (int(self.transform.width), int(self.transform.height))
            )

    def draw(self, screen):
        direction = getattr(self.transform, "direction", "right")
        image_to_draw = self.sprites.get(direction, self.image)
        screen.blit(image_to_draw, (self.transform.x, self.transform.y))