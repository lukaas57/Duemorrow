from game.components.sound import SoundComponent


class Value:
    def __init__(self, value):
        self.value = value


class StatsComponent:
    def __init__(self, hp: Value, speed: Value, damage: Value, energy=0, defense=0, xp=0, coins=0):
        self.max_hp = Value(hp)
        self.current_hp = Value(hp)

        self.xp = Value(xp)

        self.max_energy = Value(energy)
        self.current_energy = Value(energy)

        self.base_speed = Value(speed)
        self.current_speed = Value(speed)

        self.damage = Value(damage)

        self.defense = Value(defense)

        self.coins = Value(coins)

        self.is_dead = False
        self.death_timer = 40

        self.death_sound = SoundComponent("game/assets/sounds/death.mp3")

    def take_damage(self, attacker) -> None:
        if self.is_dead:
            return

        dmg = attacker.stats.damage.value
        self.current_hp.value = max(0, self.current_hp.value - dmg)

        if self.current_hp.value == 0:
            self.is_dead = True
            self.death_sound.play()

    def update(self) -> None:
        if self.is_dead and self.death_timer > 0:
            self.death_timer -= 1
