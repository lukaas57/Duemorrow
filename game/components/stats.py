class Stat:
    def __init__(self, value):
        self.value = value

class StatsComponent:
    def __init__(self, hp, speed):
        self.max_hp = Stat(hp)
        self.current_hp = Stat(hp)

        self.base_speed = Stat(speed)
        self.current_speed = Stat(speed)