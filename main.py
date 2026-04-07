import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    player_init_x = SCREEN_WIDTH / 2
    player_init_y = SCREEN_HEIGHT / 2
    player = Player(player_init_x, player_init_y)

    asteroid_field = AsteroidField()

    initial_message = "\n".join(
        [
            f"Starting Asteroids with pygame version: {pygame.version.ver}",
            f"Screen width: {SCREEN_WIDTH}",
            f"Screen height: {SCREEN_HEIGHT}"
        ]
    )

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        for object in updatable:
            object.update(dt)

        for object in drawable:
            object.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

    print(initial_message)

if __name__ == "__main__":
    main()
