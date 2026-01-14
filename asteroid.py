import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH )

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self, shot):
        asteroid_kind = self.radius // ASTEROID_MIN_RADIUS
        if asteroid_kind > 1:
            log_event("asteroid_split")
            angle_change = random.uniform(20, 50)
            new_asteroid_1 = Asteroid(self.position[0], self.position[1], ASTEROID_MIN_RADIUS * (asteroid_kind - 1))
            new_asteroid_1.velocity = self.velocity.rotate(angle_change) * 1.2
            new_asteroid_2 = Asteroid(self.position[0], self.position[1], ASTEROID_MIN_RADIUS * (asteroid_kind - 1))
            new_asteroid_2.velocity = self.velocity.rotate(-angle_change) * 1.2
        shot.kill() 
        self.kill()