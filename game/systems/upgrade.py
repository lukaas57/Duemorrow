import random

from pygame import Vector2

from game.components.stats import StatsComponent
from game.components.ui.button import Button
from game.components.ui.upgrade_card import UpgradeCard
from utils import TILE_SIZE, WIDTH, HEIGHT, load_json_list


def add_stat(value, stat):
    stat.value += value

class UpgradeScreen:

    def __init__(self, stats : StatsComponent):
        self.active = False
        self.stats = stats
        self.upgrades = load_json_list("game/systems/upgrades.json")
        self.needed_xp = 2
        self.cards = []
        self.applied_upgrades = []

        self.active_timer = 2

    def get_cards(self, on_click):
        upgrades = self.upgrades

        cards = []

        one_width = 3 * TILE_SIZE
        one_height = 5 * TILE_SIZE
        offset = one_width + TILE_SIZE
        width = 3 * one_width + 2 * TILE_SIZE
        screen_center_x = WIDTH // 2
        screen_center_y = HEIGHT // 2
        draw_pos_x = screen_center_x - width // 2
        draw_pos_y = screen_center_y - one_height // 2

        random_upgrades = random.sample(self.upgrades, 3)
        for i, upgrade in enumerate(random_upgrades):
            on_click = lambda u=upgrade: self.apply_upgrade(u)

            card = UpgradeCard(draw_pos_x + offset * i, draw_pos_y, on_click=on_click)
            card.set_icon(upgrade["icon"])
            card.set_name(upgrade["name"])
            card.set_description(upgrade["description"])

            cards.append(card)

        return cards

    def apply_upgrade(self, upgrade_data):
        self.applied_upgrades.append(upgrade_data)
        self.stats.xp.value -= self.needed_xp
        self.stats.add_upgrade()
        self.needed_xp = min(2 + 2 * len(self.applied_upgrades), 40)

        stat_name = upgrade_data["stat"]
        value = upgrade_data["value"]

        match stat_name:
            case "max_hp":
                self.stats.add_max_hp(value)
                self.stats.heal(value)

            case "max_energy":
                self.stats.add_max_energy(value)

            case "damage":
                self.stats.add_damage(value)

            case "base_speed":
                self.stats.add_speed(value)

            case "defense":
                self.stats.add_defense(value)

            case "knockback":
                self.stats.add_knockback(value)

            case _:
                print(f"Unknown stat: {stat_name}")

        self.toggle_active()

    def toggle_active(self):
        self.active = not self.active

    def handle_event(self, event):
        if self.active:
            for card in self.cards:
                card.handle_event(event)
                if not  self.active:
                    break

    def update(self, mouse_pos):
        if self.stats.xp.value >= self.needed_xp:
            if not self.active:
                self.active = True
                self.cards = self.get_cards(self.toggle_active)

        if self.active:
            for card in self.cards:
                card.update(mouse_pos)

    def draw(self, screen, camera):
        if self.active:
            for card in self.cards:
                card.draw(screen, camera)



