import math
import random

from pygame import Surface

from game.components.movement import move_towards
from game.components.sound import SoundComponent
from game.components.sprite import SpriteComponent
from game.components.transform import TransformComponent
from game.components.ui.tracker import Value
from game.entities.player import Player
from game.tools.camera import Camera
from utils import TILE_SIZE, PIXEL_SIZE, FPS


class ResourceDrop:
    def __init__(self, transform: TransformComponent, value: int, resource_type: str):
        offset_x = random.randint(-5,5)
        offset_y = random.randint(-5,5)


        # "xp", "coin", "energy", "hp"
        self.resource_type = resource_type

        self.transform = TransformComponent(transform.x + offset_x * PIXEL_SIZE,transform.y + offset_y * PIXEL_SIZE , width=TILE_SIZE//2, height=TILE_SIZE//2)
        self.sprite = SpriteComponent(self.transform, image_path=f"game/assets/textures/icons/{self.resource_type}.png")
        self.value = value

        self.sound = SoundComponent("game/assets/sounds/collect3.mp3")

        self.expired = False
        self.despawn_timer = 30

        self.magnet_strength = 2
        self.magnet_distance = 150

    def add_resource(self, player: Player) -> None:
        match self.resource_type:
            case "xp":
                player.stats.add_xp(self.value)
            case "coin":
                player.stats.add_coins(self.value)
            case "energy":
                player.stats.add_energy(self.value)
            case "hp":
                player.stats.heal(self.value)
            case _:
                print("Unknown type of resource")

    def collect(self, player: Player) -> None:
        self.add_resource(player)
        self.expired = True
        self.sound.play()

    def update(self, player: Player, dt) -> None:
        if self.expired:
            return

        if self.despawn_timer > 0:
            self.despawn_timer -= dt
        else:
            self.expired = True
            return

        if player.transform.position.distance_to(self.transform.position) <= self.magnet_distance:
            move_towards(self.transform.position, player.transform.position, self.magnet_strength, dt)
            self.magnet_strength *= math.exp(3.0 * dt)
        else:
            self.magnet_strength = 2

        if self.transform.check_collision(player.transform):
            self.collect(player)

    def draw(self, screen: Surface, camera: Camera) -> None:
        if self.despawn_timer < 2.0:
            if int(self.despawn_timer / 0.15) % 2 == 0:
                return

        self.sprite.draw(screen, camera, True)