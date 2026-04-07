import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    initial_message = "\n".join(
        [
            f"Starting Asteroids with pygame version: {pygame.version.ver}",
            f"Screen width: {SCREEN_WIDTH}",
            f"Screen height: {SCREEN_HEIGHT}"
        ]
    )
    print(initial_message)

if __name__ == "__main__":
    main()
