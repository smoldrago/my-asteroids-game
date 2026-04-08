import pygame


# Base class for all game objects (Player, Asteroid).
# Inheriting from pygame.sprite.Sprite lets instances be managed
# by Sprite Groups, which handle bulk update/draw calls.
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # If a subclass has a `containers` class attribute set before
        # instantiation, register this sprite into those groups automatically.
        # This is set in main.py before any objects are created, e.g.:
        #   Player.containers = (updatable, drawable)
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # Stub — subclasses must override this to render themselves.
        pass

    def update(self, dt):
        # Stub — subclasses must override this to define movement/behavior.
        # dt is delta time: seconds elapsed since the last frame (~0.016s at 60fps).
        pass

    def collides_with(self, other):
        # Two circles overlap when the distance between their centers
        # is less than or equal to the sum of their radii.
        return self.position.distance_to(other.position) <= self.radius + other.radius
