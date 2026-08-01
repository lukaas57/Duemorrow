from pygame import Surface

from game.components.sprite import SpriteComponent
from game.components.stats import Value, StatsComponent
from game.components.transform import TransformComponent
from game.components.ui.text import TextComponent
from game.tools.camera import Camera
from utils import TILE_SIZE


class ValueTrackerComponent:

    def __init__(self, x: int, y: int, value: Value, image_path="game/assets/textures/placeholder.png", size=24, spacing=8):
        self.value = value

        self.transform = TransformComponent(x, y, width=TILE_SIZE // 2, height=TILE_SIZE // 2)
        self.sprite = SpriteComponent(self.transform, image_path=image_path)

        text_x = self.transform.x + self.transform.width + spacing
        text_y = self.transform.get_center()[1] - (size // 2)

        self.text = TextComponent(text_x, text_y, str(int(self.value.value)), size=size)

    def update(self, whole=None) -> None:
        string = str(round(self.value.value,1))
        if whole:
            string = string + f"/{whole}"
        self.text.set_text(string)

    def draw(self, screen: Surface, camera: Camera) -> None:
        self.sprite.draw(screen, camera)
        self.text.draw(screen, camera,shadow=True)


class StatsTrackerComponent:
    def __init__(self, stats: StatsComponent, x=20, y=20, spacing=8):
        self.stats = stats
        self.trackers = []

        stats_data = [
            (self.stats.current_hp, "game/assets/textures/icons/hp.png"),
            (self.stats.xp, "game/assets/textures/icons/level.png"),
            (self.stats.current_energy, "game/assets/textures/icons/energy.png"),
            (self.stats.coins, "game/assets/textures/icons/coin.png"),

            (self.stats.damage, "game/assets/textures/icons/damage.png"),
            (self.stats.defense, "game/assets/textures/icons/defense.png"),
            (self.stats.current_speed, "game/assets/textures/icons/speed.png")
        ]

        current_y = y
        for value, icon_path in stats_data:
            if icon_path:
                tracker = ValueTrackerComponent(x, current_y, value, icon_path)
            else:
                tracker = ValueTrackerComponent(x, current_y, value)
            self.trackers.append(tracker)

            current_y += tracker.transform.height + spacing

    def update(self, whole=None) -> None:
        for i, tracker in enumerate(self.trackers):
            if i == 1:
                tracker.update(whole=whole)
            else:
                tracker.update()

    def draw(self, screen: Surface, camera: Camera) -> None:
        for tracker in self.trackers:
            tracker.draw(screen, camera)