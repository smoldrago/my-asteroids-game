import pygame
from constants import SHOT_RADIUS, LINE_WIDTH
from circleshape import CircleShape

# Shot behaves almost identically to Asteroid — a circle that moves in a
# straight line. The difference is its radius, speed, and which groups it
# belongs to (shots group instead of asteroids group).
class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        # velocity is set by Player.shoot() right after construction

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        # Moves in a straight line, same pattern as Asteroid
        self.position += self.velocity * dt
