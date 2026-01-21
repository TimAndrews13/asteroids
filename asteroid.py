import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

class Asteroid(CircleShape):
    #Asteroid class constructor 
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    #overide draw method from CircleShape
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    #override update method from CircleShape
    def update(self, dt):
        self.position += (self.velocity * dt)