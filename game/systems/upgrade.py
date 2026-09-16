import random

import pygame
from pygame import Vector2

from game.components.stats import StatsComponent
from game.components.ui.button import Button
from game.components.ui.upgrade_card import UpgradeCard
from utils import TILE_SIZE, load_json_list, resource_path
import utils

def add_stat(value, stat):
    stat.value += value

class UpgradeScreen:

    def __init__(self, stats : StatsComponent):
        self.active = False
        self.stats = stats
        self.upgrades = load_json_list(resource_path("game/systems/upgrades.json"))
        self.needed_xp = 2
        self.cards = []
        self.applied_upgrades = []

        self.window_size = Vector2(11 * TILE_SIZE, 5 * TILE_SIZE)
        self.offset = 4 * TILE_SIZE

        self.last_screen_size = (0,0)

        self.active_timer = 2

        self.dark_overlay = pygame.Surface((0, 0))
        self.dark_overlay.set_alpha(160)
        self.dark_overlay.fill((0, 0, 0))

    def get_cards(self, on_click):
        upgrades = self.upgrades
        cards = []

        random_upgrades = random.sample(self.upgrades, 3)
        for upgrade in random_upgrades:
            on_click = lambda u=upgrade: self.apply_upgrade(u)

            card = UpgradeCard(0, 0, on_click=on_click)
            card.set_icon(upgrade["icon"])
            card.set_name(upgrade["name"])
            card.set_description(upgrade["description"])

            cards.append(card)

        return cards

    def update_position(self, screen, sw, sh):
        if screen.get_size() != self.last_screen_size:
            self.last_screen_size = (sw,sh)
            self.dark_overlay = pygame.Surface(self.last_screen_size)
            self.dark_overlay.set_alpha(160)
            self.dark_overlay.fill((0, 0, 0))

        center = Vector2(sw//2, sh//2)
        draw_position = center - self.window_size//2

        for i, card in enumerate(self.cards):
            card.button.update_position(draw_position.x + i * self.offset, draw_position.y)

    def apply_upgrade(self, upgrade_data):
        self.applied_upgrades.append(upgrade_data)
        self.stats.xp.value -= self.needed_xp
        self.stats.add_upgrade()
        self.needed_xp = min(2 + 2 * len(self.applied_upgrades), 40)
        self.stats.add_effect()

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
            self.update_position(screen ,screen.get_width(), screen.get_height())

            screen.blit(self.dark_overlay, (0, 0))

            for card in self.cards:
                card.draw(screen, camera)



