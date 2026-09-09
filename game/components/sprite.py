import pygame.transform
from utils import PIXEL_SIZE, COLORS
from game.tools.camera import Camera


class SpriteComponent:
    def __init__(self, transform, image_path="game/assets/textures/placeholder.png"):
        self.transform = transform
        self.image_path = image_path
        self.image = None
        self.shadow_surface = None
        self.set_image(image_path)

    def set_image(self, image_path):
        self.image_path = image_path
        self.image = pygame.transform.scale(
            pygame.image.load(image_path).convert_alpha(),
            (int(self.transform.width), int(self.transform.height))
        )

        mask = pygame.mask.from_surface(self.image)
        self.shadow_surface = mask.to_surface(setcolor=COLORS[0], unsetcolor=(0, 0, 0, 0))

    def draw(self, screen, camera: Camera, shadow=False):
        draw_pos = camera.apply(self.transform)

        if shadow and self.shadow_surface:
            shadow_draw_pos = (draw_pos[0], draw_pos[1] + PIXEL_SIZE)
            screen.blit(self.shadow_surface, shadow_draw_pos)

        screen.blit(self.image, draw_pos)



class DirectionalSpriteComponent(SpriteComponent):
    def __init__(self, transform, initial_image_path):
        self.transform = transform
        self.current_path = None
        self.sprites = {}

        self.update_textures(initial_image_path)

    def update_textures(self, image_path):
        if self.current_path == image_path:
            return

        self.current_path = image_path
        raw_image = pygame.image.load(image_path).convert_alpha()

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

    def draw(self, screen, camera: Camera):
        direction = getattr(self.transform, "direction", "right")
        image_to_draw = self.sprites.get(direction, pygame.Surface((0, 0)))

        draw_pos = camera.apply(self.transform)

        screen.blit(image_to_draw, draw_pos)


class AnimationComponent:
    def __init__(self, image_paths, frame_duration=0.05, loop=False):
        self.image_paths = image_paths
        self.frame_duration = frame_duration
        self.loop = loop

        self.current_frame_index = 0
        self.timer = 0.0
        self.is_finished = False

    def update(self, dt):
        if self.is_finished:
            return

        self.timer += dt
        if self.timer >= self.frame_duration:
            self.timer = 0.0
            self.current_frame_index += 1

            if self.current_frame_index >= len(self.image_paths):
                if self.loop:
                    self.current_frame_index = 0
                else:
                    self.current_frame_index = len(self.image_paths) - 1
                    self.is_finished = True

    def get_current_path(self):
        return self.image_paths[self.current_frame_index]

class EntitySpriteComponent:
    def __init__(self, transform, movement,  stats, image_path):
        self.movement = movement
        self.transform = transform
        self.stats = stats

        self.sprite = SpriteComponent(self.transform, image_path)

        self.default_sprite_path = image_path

        images_path = image_path.split(".")
        movement_sprites = [f"{images_path[0]}_movement_{i}.{images_path[1]}" for i in range(1, 3)]
        self.animation = AnimationComponent(movement_sprites, 0.25, True)

        self.death_sprite_path = f"{images_path[0]}_dead.png"
        self.death_sprite_set = False

    def update(self, dt):
        if self.stats.is_dead:
            if not self.death_sprite_set:
                self.sprite.set_image(self.death_sprite_path)
                self.death_sprite_set = True
            return

        if self.movement.is_moving:
            self.animation.update(dt)
            self.sprite.set_image(self.animation.get_current_path())
        elif self.sprite.image_path != self.default_sprite_path:
            self.sprite.set_image(self.default_sprite_path)

    def draw(self, screen, camera):
        self.sprite.draw(screen, camera)
