from game.components.transform import TransformComponent
import utils

class Camera:
    def __init__(self, target: TransformComponent | None = None):
        self.target = target
        self.x = 0.0
        self.y = 0.0

        self.smoothness = 0.05

        if self.target:
            self.x = self.target.get_center()[0] - utils.WIDTH // 2
            self.y = self.target.get_center()[1] - utils.HEIGHT // 2

    def apply(self, transform) -> tuple[float, float]:
        return int(transform.x - self.x), int(transform.y - self.y)

    def update(self, screen) -> None:
        if not self.target:
            return

        sw, sh = screen.get_width(), screen.get_height()

        desired_x = self.target.get_center()[0] - sw // 2
        desired_y = self.target.get_center()[1] - sh // 2

        if abs(desired_x - self.x) < 0.1:
            self.x = desired_x
        else:
            self.x += (desired_x - self.x) * self.smoothness

        if abs(desired_y - self.y) < 0.1:
            self.y = desired_y
        else:
            self.y += (desired_y - self.y) * self.smoothness