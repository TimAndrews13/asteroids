import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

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

    #create asteroid splitting method
    def split(self):
        #asteroid is destroyed
        self.kill()
        #check for if asteroid splists
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle_degree = random.uniform(20, 50)
            first_asteroid_velocity = self.velocity.rotate(angle_degree)
            second_asteroid_velocity = self.velocity.rotate(-angle_degree)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            Asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
            Asteroid_1.velocity = first_asteroid_velocity * 1.2
            Asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
            Asteroid_2.velocity = second_asteroid_velocity * 1.2