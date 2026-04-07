import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # degrees, increases clockwise

    def triangle(self):
        # Build three points for the ship triangle using vector math.
        # Start with a unit vector pointing "up" (0,1) and rotate it to the
        # ship's current facing direction.
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        # The right vector is perpendicular to forward (rotated 90°), scaled
        # to control how wide the triangle base is.
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius          # nose (tip)
        b = self.position - forward * self.radius - right  # rear-left
        c = self.position - forward * self.radius + right  # rear-right
        return [a, b, c]

    def draw(self, screen):
        # Draw only the outline (LINE_WIDTH > 0 means hollow polygon)
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        # Multiply by dt so rotation speed is consistent regardless of frame rate
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.move(dt)           # move forward
        if keys[pygame.K_a]:
            self.rotate(-dt)        # turn left (negative dt reverses direction)
        if keys[pygame.K_s]:
            self.move(-dt)          # move backward
        if keys[pygame.K_d]:
            self.rotate(dt)         # turn right

    def move(self, dt):
        # Rotate a unit vector to match the ship's facing, then scale by
        # speed and dt to get a frame-rate-independent displacement.
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
