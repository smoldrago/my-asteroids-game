import pygame
from constants import LINE_WIDTH
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # velocity is set after construction by AsteroidField.spawn()

    def draw(self, screen):
        # LINE_WIDTH > 0 draws a hollow circle (outline only)
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        # Asteroids move in a straight line — no steering, just constant velocity.
        # Multiplying by dt keeps movement frame-rate independent (pixels/second).
        self.position += self.velocity * dt
