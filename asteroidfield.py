import pygame
import random
from asteroid import Asteroid
from constants import *

# AsteroidField is not a visible object — it's a pure spawner.
# It ticks via the `updatable` group and fires new Asteroids on a timer.
class AsteroidField(pygame.sprite.Sprite):
    # Each entry describes one screen edge as [direction_vector, position_lambda].
    # direction_vector: the inward direction asteroids on this edge should travel.
    # position_lambda: called with a random 0–1 float to produce a spawn point
    #                  just off-screen along that edge.
    edges = [
        [
            pygame.Vector2(1, 0),                                               # left edge → move right
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),  # spawn off left side
        ],
        [
            pygame.Vector2(-1, 0),                                              # right edge → move left
            lambda y: pygame.Vector2(
                SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT
            ),
        ],
        [
            pygame.Vector2(0, 1),                                               # top edge → move down
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ],
        [
            pygame.Vector2(0, -1),                                              # bottom edge → move up
            lambda x: pygame.Vector2(
                x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ],
    ]

    def __init__(self):
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.spawn_timer = 0.0

    def spawn(self, radius, position, velocity):
        # Creating an Asteroid auto-registers it into the sprite groups
        # because Asteroid.containers was set in main.py before this runs.
        asteroid = Asteroid(position.x, position.y, radius)
        asteroid.velocity = velocity

    def update(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer > ASTEROID_SPAWN_RATE_SECONDS:
            self.spawn_timer = 0

            # Pick a random edge, then build a velocity pointing inward at
            # a random speed. Rotate ±30° so asteroids don't always fly
            # straight toward the center.
            edge = random.choice(self.edges)
            speed = random.randint(40, 100)
            velocity = edge[0] * speed
            velocity = velocity.rotate(random.randint(-30, 30))
            # Call the lambda with a random 0–1 value to get a position
            # anywhere along that edge.
            position = edge[1](random.uniform(0, 1))
            # ASTEROID_KINDS=3 gives small/medium/large asteroids
            kind = random.randint(1, ASTEROID_KINDS)
            self.spawn(ASTEROID_MIN_RADIUS * kind, position, velocity)
