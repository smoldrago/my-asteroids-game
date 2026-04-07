import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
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
            pass
        screen.fill("black")
        pygame.display.flip()

    print(initial_message)

if __name__ == "__main__":
    main()
