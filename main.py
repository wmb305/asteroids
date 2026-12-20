import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt: float = 0.0

    # defined sprite groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # creates the container field for the Player class
    Player.containers = (updatable, drawable)

    # creates the containers field for the Asteroids class
    Asteroid.containers = (asteroids, updatable, drawable)

    # creates the containers fields for the AsteroidField class
    AsteroidField.containers = (updatable)

    # creates the containers fields for the Shot Class
    Shot.containers = (shots, drawable, updatable)

    # object class initializations
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    astroidfield = AsteroidField()

    # main game loop
    while True:
        log_state()
        for event in pygame.event.get():
            pass
        dt = clock.tick(60) / 1000
        print(f"{dt}")
        screen.fill("black")
        updatable.update(dt)

        # iterate and if our player collides with object - end game.
        for asteroid in asteroids:
            if player.collide_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        # shot and collision loop
        for asteroid in asteroids:
            for shot in shots:
                if shot.collide_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
        # for loop tp close game screen
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
