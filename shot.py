from circleshape import CircleShape
import pygame
import constants
class Shot(CircleShape):
    def __init(self, x, y, radius):
        super().__(x,y,radius)
        self.velocity = pygame.Vector2(0,0)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position), self.radius, constants.LINE_WIDTH )

    def update(self, dt):
        self.position += self.velocity * dt


