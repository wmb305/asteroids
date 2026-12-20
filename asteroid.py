import pygame, random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from player import Player

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        # generate random angle between 20 and 50
        rand_num = random.uniform(20, 50)
        vector2 = self.velocity.rotate(rand_num)
        negative_vector2 = self.velocity.rotate(-rand_num)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid3 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = vector2 * 1.2
        asteroid3.velocity = negative_vector2 * 1.2
