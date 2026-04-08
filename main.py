import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Sprite Groups let us call update/draw on every object at once
    # without keeping track of individual instances.
    updatable = pygame.sprite.Group()  # everything that moves/ticks
    drawable = pygame.sprite.Group()  # everything that renders
    asteroids = pygame.sprite.Group()  # asteroids only (for collision checks later)
    shots = pygame.sprite.Group()  # shots only (for collision checks against asteroids)

    # Setting `containers` on the CLASS before instantiation means any new
    # Player() or Asteroid() will automatically register itself into these groups.
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable  # spawner ticks but doesn't draw
    Shot.containers = (
        shots,
        drawable,
        updatable,
    )  # shots tick, render, and are checked for hits

    player_init_x = SCREEN_WIDTH / 2
    player_init_y = SCREEN_HEIGHT / 2
    player = Player(player_init_x, player_init_y)

    asteroid_field = AsteroidField()

    initial_message = "\n".join(
        [
            f"Starting Asteroids with pygame version: {pygame.version.ver}",
            f"Screen width: {SCREEN_WIDTH}",
            f"Screen height: {SCREEN_HEIGHT}",
        ]
    )

    print(initial_message)  # printed once before the loop starts; was previously unreachable after the loop

    # The game loop — runs once per frame (target: 60fps)
    while True:
        log_state()  # snapshot game state to file ~once/second for debugging

        # Process OS/window events (e.g. clicking the close button)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")  # clear the previous frame

        # Move/tick every object. dt keeps speed frame-rate independent:
        # position += speed * dt means "pixels per second" regardless of fps.
        for object in updatable:
            object.update(dt)

        # Collision detection: check if the player overlaps any asteroid.
        # collides_with() compares circle radii — no pixel-perfect detection needed
        # for this style of game.
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # For each asteroid still alive, check every shot against it.
            # kill() removes the sprite from all its groups, so it stops
            # being updated, drawn, and checked in future frames.
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()  # destroys asteroid and spawns two smaller ones (unless already minimum size)

        # Render every object onto the screen surface
        for object in drawable:
            object.draw(screen)

        pygame.display.flip()  # push the finished frame to the display
        dt = clock.tick(60) / 1000  # wait to cap at 60fps, then record elapsed seconds


if __name__ == "__main__":
    main()
