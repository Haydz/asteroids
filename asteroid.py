from circleshape import CircleShape
import constants
import pygame
import random
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y, radius)         
        #self.x = x
        #self.y = y
        #self.radius = radius
        self.velocity = pygame.Vector2(0,0)
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position), self.radius, constants.LINE_WIDTH )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_num = random.uniform(20,50)
            new_vector_a = self.velocity.rotate(random_num)
            new_vector_b = -self.velocity.rotate(random_num)
            old_radius = self.radius
            new_radius = old_radius - constants.ASTEROID_MIN_RADIUS
            asteroid_a = Asteroid(self.position.x,self.position.y, new_radius)
            asteroid_a.velocity = new_vector_a * 1.2

            asteroid_b = Asteroid(self.position.x,self.position.y, new_radius)
            asteroid_b.velocity = new_vector_b *1.2

