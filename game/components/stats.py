from game.components.effect import EffectComponent
from game.components.sound import SoundComponent


class Value:
    def __init__(self, value):
        self.value = value


class StatsComponent:
    def __init__(self, hp: int, speed: int, damage: int, energy=0, defense=0, xp=0, coins=0, knockback=5):
        self.max_hp = Value(hp)
        self.current_hp = Value(hp)

        self.coins = Value(coins)
        self.xp = Value(xp)
        self.total_xp = Value(0)
        self.total_upgrades = Value(0)
        self.enemies_killed = Value(0)

        self.max_energy = Value(energy)
        self.current_energy = Value(energy)
        self.energy_regen = 1

        self.base_speed = Value(speed)
        self.current_speed = Value(speed)

        self.damage = Value(damage)
        self.defense = Value(defense)
        self.knockback = Value(knockback)

        self.day_summary = None

        self.is_dead = False
        self.death_timer = 40

        self.effects = []

        self.death_sound = SoundComponent("game/assets/sounds/death.wav")
        self.damage_sound = SoundComponent("game/assets/sounds/hurt.wav")

    def add_effect(self, duration=1, type="shield"):
        for effect in self.effects:
            if effect.effect == type:
                effect.timer = duration
                return

        self.effects.append(EffectComponent(duration, type))

    def set_day_summary(self, day_summary):
        self.day_summary = day_summary

    def add_xp(self, value: int) -> None:
        self.xp.value += value
        self.total_xp.value += value

        if self.day_summary:
            self.day_summary.xp_gained += value

    def add_upgrade(self):
        self.total_upgrades.value += 1

        if self.day_summary:
            self.day_summary.upgrade_count += 1

    def heal(self, value: int) -> None:
        self.current_hp.value = min(self.current_hp.value + value, self.max_hp.value)

    def add_max_hp(self, value):
        self.max_hp.value += value

    def restore_hp(self):
        self.current_hp.value = self.max_hp.value

    def add_coins(self, value: int) -> None:
        self.coins.value += value

        if self.day_summary:
            self.day_summary.coins_earned += value

    def add_kill(self):
        self.enemies_killed.value += 1

        if self.day_summary:
            self.day_summary.enemies_killed += 1

    def add_speed(self, value):
        self.base_speed.value += value
        self.current_speed.value += value

    def add_defense(self, value):
        self.defense.value += value

    def add_damage(self, value):
        self.damage.value += value

    def add_max_energy(self, value):
        self.max_energy.value += value

    def add_knockback(self, value):
        self.knockback.value += value

    def add_energy(self, value: int) -> None:
        self.current_energy.value = min(self.current_energy.value + value, self.max_energy.value)

    def restore_energy(self, dt) -> None:
        if self.max_energy.value != 0 and self.max_energy.value != self.current_energy.value:
            self.current_energy.value = min(self.current_energy.value + self.energy_regen * dt, self.max_energy.value)

    def use_energy(self, value: int) -> bool:
        if self.current_energy.value - value < 0:
            return False

        self.current_energy.value -= value
        return True

    def take_damage(self, attacker) -> None:
        if self.is_dead:
            return

        for effect in self.effects:
            if effect.effect == "shield":
                return

        dmg = max(attacker.stats.damage.value - self.defense.value, 1)
        self.current_hp.value = max(0, self.current_hp.value - dmg)

        if self.current_hp.value == 0:
            self.is_dead = True
            self.death_sound.play()
        else:
            self.damage_sound.play()

    def update(self, dt) -> None:
        if self.is_dead and self.death_timer > 0:
            self.death_timer -= 1

        for effect in self.effects[:]:
            effect.update(dt)

            if not effect.active:
                self.effects.remove(effect)

        self.restore_energy(dt)