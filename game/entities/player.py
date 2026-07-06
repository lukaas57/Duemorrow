import pygame.key
from utils import *
from game.entities import entity
from game.effects import particle

class Player(entity.Entity):

    def __init__(self, image="game/assets/placeholder.png", size=TILE_SIZE, x=WIDTH//2, y=HEIGHT//2, speed=10):
        super().__init__(image, size, x, y, speed)

        self.inventory = []

        self.slash_sound = pygame.mixer.Sound(resource_path("game/assets/sounds/slash.mp3"))
        self.slash_frames = [pygame.transform.scale(pygame.image.load(resource_path(f"game/assets/textures/slash{i}.png")).convert_alpha(), (TILE_SIZE,TILE_SIZE*3)) for i in range(1,5)]
        self.active_slash = None

        self.direction = "right"

    def get_items(self):
        inv = []
        self.inventory = inv

    def draw(self, screen):
        super().draw(screen)
        if self.active_slash and not self.active_slash.is_finished:
            self.active_slash.draw(screen)

    def update(self):
        keys = pygame.key.get_pressed()
        speed = self.speed

        if (keys[pygame.K_DOWN] and (keys[pygame.K_RIGHT] or keys[pygame.K_LEFT])) or (
                keys[pygame.K_UP] and (keys[pygame.K_RIGHT] or keys[pygame.K_LEFT])):
            speed = self.speed * 0.7

        if keys[pygame.K_UP]:
            self.y -= speed
            self.direction = "up"

        if keys[pygame.K_DOWN]:
            self.y += speed
            self.direction = "down"

        if keys[pygame.K_RIGHT]:
            self.x += speed
            self.direction = "right"

        if keys[pygame.K_LEFT]:
            self.x -= speed
            self.direction = "left"

        if self.active_slash:
            self.active_slash.update(self)

            if self.active_slash.is_finished:
                self.active_slash = None

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if self.active_slash is None:
                    self.slash_sound.play()

                    offset_x = 0
                    offset_y = 0
                    flip_x = False
                    angle = 0

                    if self.direction == "right":
                        offset_x = 64
                    elif self.direction == "left":
                        offset_x = -64
                        flip_x = True
                    elif self.direction == "up":
                        offset_y = -64
                        angle = 90
                    elif self.direction == "down":
                        offset_y = 64
                        angle = -90

                    self.active_slash = particle.Particle(
                        x=self.x,
                        y=self.y,
                        frames=self.slash_frames,
                        flip_x=flip_x,
                        offset_x=offset_x,
                        offset_y=offset_y,
                        angle=angle
                    )

