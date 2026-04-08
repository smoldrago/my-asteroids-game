import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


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

    def split(self):
        # Always destroy this asteroid first, regardless of size.
        self.kill()

        # Small asteroids (minimum size) are destroyed outright — no children.
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        # Pick a random angle to fan the two child asteroids apart.
        # One rotates clockwise, the other counter-clockwise by the same amount.
        new_angle = random.uniform(20, 50)
        velocity_1 = self.velocity.rotate(new_angle)
        velocity_2 = self.velocity.rotate(-new_angle)

        # Children are one size tier smaller than the parent.
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        # Speed up the children slightly so the split feels dynamic.
        asteroid_1.velocity = velocity_1 * 1.2
        asteroid_2.velocity = velocity_2 * 1.2
