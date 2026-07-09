class StatsComponent:
    def __init__(self, hp, speed):
        self.max_hp = hp
        self.current_hp = hp

        self.base_speed = speed
        self.current_speed = speed