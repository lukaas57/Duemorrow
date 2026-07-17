from game.components.sound import SoundComponent


class Stat:
    def __init__(self, value):
        self.value = value

class StatsComponent:
    def __init__(self, hp, speed, damage):
        self.max_hp = Stat(hp)
        self.current_hp = Stat(hp)

        self.base_speed = Stat(speed)
        self.current_speed = Stat(speed)

        self.damage = Stat(damage)

        self.is_dead = False
        self.death_timer = 40

        self.death_sound = SoundComponent("game/assets/sounds/death.mp3")

    def take_damage(self, attacker):
        if self.is_dead:
            return

        dmg = attacker.stats.damage.value
        self.current_hp.value = max(0, self.current_hp.value - dmg)

        if self.current_hp.value == 0:
            self.is_dead = True
            self.death_sound.play()

    def update(self):
        if self.is_dead and self.death_timer > 0:
            self.death_timer -= 1