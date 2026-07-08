import pygame.key


class MovementComponent:
    def __init__(self, player):
        self.player = player

        self.input_stack = []

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                self.input_stack.append("left")
            elif event.key == pygame.K_RIGHT:
                self.input_stack.append("right")
            elif event.key == pygame.K_UP:
                self.input_stack.append("up")
            elif event.key == pygame.K_DOWN:
                self.input_stack.append("down")

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT and "left" in self.input_stack:
                self.input_stack.remove("left")
            elif event.key == pygame.K_RIGHT and "right" in self.input_stack:
                self.input_stack.remove("right")
            elif event.key == pygame.K_UP and "up" in self.input_stack:
                self.input_stack.remove("up")
            elif event.key == pygame.K_DOWN and "down" in self.input_stack:
                self.input_stack.remove("down")

    def update(self):
        keys = pygame.key.get_pressed()
        direction = self.player.transform.direction

        dx = 0
        dy = 0

        if keys[pygame.K_LEFT]:
            dx += -1
        if keys[pygame.K_RIGHT]:
            dx += 1
        if keys[pygame.K_UP]:
            dy += -1
        if keys[pygame.K_DOWN]:
            dy += 1


        if self.input_stack:
            direction = self.input_stack[-1]


        if dx != 0 and dy != 0:
            dx *= 0.7
            dy *= 0.7


        transform = self.player.transform
        speed = self.player.stats.current_speed

        transform.x += dx * speed
        transform.y += dy * speed